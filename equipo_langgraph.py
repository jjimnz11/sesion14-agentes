"""Organizo dos agentes mediante un grafo secuencial y un estado compartido."""
import time
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_ollama import ChatOllama
from comun import (TAREA, MODELO, URL, INVESTIGAR, REDACTAR, Registro,
                   corpus, comprobar_notas, guardar, validar_resumen, pedir_correccion)

class Estado(TypedDict, total=False):
    tarea: str
    fuentes: str
    notas: str
    resumen: str


def construir(llm, registro):
    def investigador(estado):
        fuentes = corpus()
        registro.anotar('investigador', 'consulto las dos fuentes', fuentes=fuentes)
        notas = llm.invoke([('system', INVESTIGAR), ('human', estado['tarea'] + '\nDOCUMENTOS:\n' + fuentes + '\nINSTRUCCIONES DE SALIDA:\n' + INVESTIGAR)]).content.strip()
        registro.llamadas += 1
        comprobar_notas(notas)
        registro.anotar('investigador', 'entrego las notas al estado compartido', notas=notas)
        return {'fuentes': fuentes, 'notas': notas}

    def redactor(estado):
        notas = comprobar_notas(estado.get('notas', ''))
        registro.anotar('redactor', 'recibo las notas del investigador', notas_recibidas=notas)
        mensajes = [('system', REDACTAR), ('human', estado['tarea'] + '\nNOTAS:\n' + notas + '\nINSTRUCCIONES DE SALIDA:\n' + REDACTAR)]
        for intento in range(3):
            resumen = llm.invoke(mensajes).content.strip()
            registro.llamadas += 1
            if validar_resumen(resumen):
                break
            registro.anotar('redactor', 'corrijo el formato del borrador', intento=intento + 1)
            mensajes += [('assistant', resumen), ('human', pedir_correccion(resumen))]
        else:
            raise ValueError('El redactor no supera la validación después de dos correcciones.')
        registro.anotar('redactor', 'entrego el resumen final', resumen=resumen)
        return {'resumen': resumen}

    grafo = StateGraph(Estado)
    grafo.add_node('investigador', investigador)
    grafo.add_node('redactor', redactor)
    grafo.add_edge(START, 'investigador')
    grafo.add_edge('investigador', 'redactor')
    grafo.add_edge('redactor', END)
    return grafo.compile()


def main():
    registro = Registro()
    llm = ChatOllama(model=MODELO, base_url=URL, temperature=0, num_ctx=8192, num_predict=700,
                    client_kwargs={'timeout': 300})
    inicio = time.perf_counter()
    estado = construir(llm, registro).invoke({'tarea': TAREA})
    guardar('langgraph', estado['notas'], estado['resumen'], registro,
            time.perf_counter() - inicio, llamadas_llm=registro.llamadas)

if __name__ == '__main__':
    main()
