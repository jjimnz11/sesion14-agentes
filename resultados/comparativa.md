# Mi comparación de los dos equipos

He usado la misma tarea, las mismas fuentes guardadas y el mismo modelo local. Estos tiempos incluyen la ejecución del equipo, pero no la descarga de fuentes ni la instalación.

| Medida | LangGraph | CrewAI |
|---|---:|---:|
| Modelo | llama3.2:3b | llama3.2:3b |
| Segundos | 19.01 | 48.18 |
| Palabras del resumen | 156 | 153 |
| Traspaso literal de las notas | Comprobado | Comprobado |
| Formato, extensión y citas | Correctos | Correctos |

## Lo que he observado

En LangGraph he controlado el orden con aristas y he podido inspeccionar el estado. En CrewAI he definido roles y tareas y he pasado la investigación con `context=[investigar]`. En ambos casos he comprobado que las notas llegan completas al redactor.

He conservado el número de llamadas al modelo de LangGraph en `metricas.json`, incluidas las correcciones de formato. En CrewAI he conservado el uso reportado por el framework en `metricas.json`; la consulta de la herramienta puede requerir pasos adicionales. He usado Ollama local y no he contratado una API de pago; el consumo de recursos y el tiempo del equipo siguen teniendo un coste.

Para esta secuencia sencilla me resulta cómodo CrewAI; elegiría LangGraph si necesitara añadir decisiones o reglas de transición específicas. No he medido el tiempo de desarrollo por separado y no lo presento como una cifra.

Una sola ejecución por versión no permite concluir que un framework sea siempre más rápido: influyen la carga del equipo, el estado del modelo y la longitud de las respuestas.
