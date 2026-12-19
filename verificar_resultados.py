"""Compruebo las evidencias guardadas y preparo una comparación reproducible."""
import json
from comun import ROOT, evaluar


def verificar(nombre):
    ruta = ROOT / 'resultados' / nombre
    notas = (ruta / 'notas.md').read_text().strip()
    resumen = (ruta / 'resumen.md').read_text().split('\n\n### Fuentes consultadas')[0].strip()
    eventos = json.loads((ruta / 'traza.json').read_text())
    entrega = next(e for e in eventos if 'notas' in e)
    recepcion = next(e for e in eventos if 'notas_recibidas' in e)
    assert entrega['notas'] == recepcion['notas_recibidas'] == notas, 'El handoff no coincide'
    assert entrega['paso'] < recepcion['paso'], 'Orden incorrecto'
    if nombre == 'crewai':
        assert notas in recepcion['contexto_real'], 'Falta el contexto real'
    assert eventos[-1]['resumen'] == resumen, 'El resumen no coincide con la traza'
    medidas = json.loads((ruta / 'metricas.json').read_text())
    validacion = evaluar(resumen)
    assert all(validacion[k] for k in ('extension_correcta', 'titulos_correctos', 'citas_validas'))
    assert all(medidas[k] == v for k, v in validacion.items())
    print(f'{nombre}: notas transmitidas sin cambios, contexto y resumen comprobados.')
    return medidas


def main():
    medidas = {nombre: verificar(nombre) for nombre in ('langgraph', 'crewai')}
    lineas = ['# Mi comparación de los dos equipos', '',
        'He usado la misma tarea, las mismas fuentes guardadas y el mismo modelo local. Estos tiempos incluyen la ejecución del equipo, pero no la descarga de fuentes ni la instalación.', '',
        '| Medida | LangGraph | CrewAI |', '|---|---:|---:|']
    for etiqueta, campo in [('Modelo', 'modelo'), ('Segundos', 'segundos'), ('Palabras del resumen', 'palabras')]:
        lineas.append(f"| {etiqueta} | {medidas['langgraph'][campo]} | {medidas['crewai'][campo]} |")
    lineas += ['| Traspaso literal de las notas | Comprobado | Comprobado |',
        '| Formato, extensión y citas | Correctos | Correctos |', '',
        '## Lo que he observado', '',
        'En LangGraph he controlado el orden con aristas y he podido inspeccionar el estado. En CrewAI he definido roles y tareas y he pasado la investigación con `context=[investigar]`. En ambos casos he comprobado que las notas llegan completas al redactor.', '',
        'He conservado el número de llamadas al modelo de LangGraph en `metricas.json`, incluidas las correcciones de formato. En CrewAI he conservado el uso reportado por el framework en `metricas.json`; la consulta de la herramienta puede requerir pasos adicionales. He usado Ollama local y no he contratado una API de pago; el consumo de recursos y el tiempo del equipo siguen teniendo un coste.', '',
        'Para esta secuencia sencilla me resulta cómodo CrewAI; elegiría LangGraph si necesitara añadir decisiones o reglas de transición específicas. No he medido el tiempo de desarrollo por separado y no lo presento como una cifra.', '',
        'Una sola ejecución por versión no permite concluir que un framework sea siempre más rápido: influyen la carga del equipo, el estado del modelo y la longitud de las respuestas.', '']
    (ROOT / 'resultados/comparativa.md').write_text('\n'.join(lineas))

if __name__ == '__main__':
    main()
