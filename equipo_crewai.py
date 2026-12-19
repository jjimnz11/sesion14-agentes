"""Defino el mismo equipo mediante roles y tareas con contexto explícito."""
import os
os.environ.update(CREWAI_TELEMETRY_OPT_OUT='true', OTEL_SDK_DISABLED='true', CREWAI_TRACING_ENABLED='false')
import time
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool
from comun import (TAREA, MODELO, URL, INVESTIGAR, REDACTAR, Registro,
                   corpus, comprobar_notas, guardar, validar_resumen, pedir_correccion)


def construir(llm, registro):
    @tool('consultar_documentacion')
    def consultar_documentacion() -> str:
        """Leo las dos fuentes oficiales de Python para investigar listas y tuplas."""
        fuentes = corpus()
        registro.anotar('investigador', 'consulto las dos fuentes', fuentes=fuentes)
        return fuentes

    investigador = Agent(role='Investigador', goal='Extraigo datos verificables con sus citas.',
        backstory='Investigo documentación técnica antes de escribir.', llm=llm,
        tools=[consultar_documentacion], allow_delegation=False, max_iter=4, max_retry_limit=1)
    redactor = Agent(role='Redactor', goal='Transformo las notas en un resumen corto en primera persona.',
        backstory='Escribo explicaciones claras basadas exclusivamente en las notas recibidas.', llm=llm,
        allow_delegation=False, max_iter=2, max_retry_limit=1)

    def entregar_notas(salida):
        if not any(e['accion'] == 'consulto las dos fuentes' for e in registro.eventos):
            raise ValueError('La investigación no ha consultado la herramienta.')
        notas = comprobar_notas(salida.raw)
        registro.anotar('investigador', 'entrego las notas mediante context', notas=notas)

    def validar_notas(salida):
        try:
            comprobar_notas(salida.raw)
            return True, salida.raw
        except ValueError:
            return False, 'Devuelve cuatro notas cortas. Cita listas con [1] y tuplas con [2]. Incluye ambas citas literalmente.'

    investigar = Task(description=TAREA + '\nPrimero uso consultar_documentacion; después: ' + INVESTIGAR,
        expected_output='Entre 4 y 6 notas breves en español con citas [1] y [2].',
        agent=investigador, callback=entregar_notas, guardrail=validar_notas, guardrail_max_retries=2)
    def validar_salida(salida):
        if validar_resumen(salida.raw):
            return True, salida.raw
        registro.anotar('redactor', 'solicito una corrección de formato')
        return False, ('Escribe de nuevo SOLO 100 palabras, no amplíes el texto. Conserva los títulos y las dos citas.\n' + pedir_correccion(salida.raw) + '\nNOTAS ORIGINALES:\n' + investigar.output.raw)

    redactar = Task(description=TAREA + '\n' + REDACTAR,
        expected_output='SOLO dos párrafos, 100 palabras en total. Títulos ## Diferencias y ## Mi elección. Citas [1] y [2].',
        agent=redactor, context=[investigar], guardrail=validar_salida, guardrail_max_retries=2)
    crew = Crew(agents=[investigador, redactor], tasks=[investigar, redactar],
                process=Process.sequential, memory=False, verbose=False)
    return crew, investigar, redactar


def main():
    registro = Registro()
    llm = LLM(model='ollama_chat/' + MODELO, base_url=URL, temperature=0,
              max_tokens=700, timeout=300)
    crew, investigar, redactar = construir(llm, registro)
    inicio = time.perf_counter()
    resultado = crew.kickoff()
    notas = comprobar_notas(investigar.output.raw)
    # Conservo el contexto efectivo que CrewAI pasó a la tarea redactora.
    contexto = redactar.prompt_context
    if notas not in contexto:
        raise ValueError('El contexto del redactor no contiene las notas del investigador.')
    registro.anotar('redactor', 'verifico el contexto recibido', notas_recibidas=notas, contexto_real=contexto)
    registro.anotar('redactor', 'entrego el resumen final', resumen=resultado.raw)
    guardar('crewai', notas, resultado.raw, registro, time.perf_counter() - inicio,
            uso_tokens=resultado.token_usage.model_dump())

if __name__ == '__main__':
    main()
