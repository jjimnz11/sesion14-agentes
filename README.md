# Sesión 14 · Mi equipo de investigación y redacción

**Jesús Jiménez**

He montado un equipo de dos agentes y he implementado el mismo flujo en **LangGraph y CrewAI**. Mi tarea consiste en explicar cuándo uso una lista y cuándo una tupla en Python, con un ejemplo de cada una. He elegido una investigación pequeña para poder revisar tanto los datos como el paso de información entre agentes.

## Mi resultado

He ejecutado ambas versiones con Ollama real: LangGraph ha generado un resumen de 156 palabras en 19,01 segundos y CrewAI uno de 153 palabras en 48,18 segundos. He verificado que las notas llegan completas al redactor y he superado diez pruebas automáticas.

He reunido los resúmenes en [SALIDA_FINAL.md](SALIDA_FINAL.md). Conservo también [mi revisión del contenido](resultados/revision.md), porque he detectado imprecisiones que las métricas de formato no comprueban.

## Los dos roles que he definido

| Agente       | Responsabilidad                                                                                       | Lo que entrega                                     |
| ------------ | ----------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| Investigador | Consulto con él dos secciones de la documentación oficial de Python 3.12 y extraigo datos relevantes. | Notas breves con las citas `[1]` y `[2]`.          |
| Redactor     | Le paso las notas y le pido una explicación en primera persona, sin añadir información externa.       | Resumen de 80 a 320 palabras con ejemplos y citas. |

He usado un patrón secuencial porque conozco el orden de la tarea. No necesito un supervisor que decida a quién llamar ni un tercer agente.

```mermaid
flowchart LR
    A[Inicio: tarea] --> B[Investigador]
    F[Documentación oficial] --> B
    B -->|Notas con citas| C[Redactor]
    C --> D[Resumen final]
```

## Cómo he conectado los agentes

En **LangGraph** he definido un `Estado` con `tarea`, `fuentes`, `notas` y `resumen`. El investigador consulta los documentos y guarda las notas; la arista `investigador → redactor` da paso al segundo agente, que lee esas mismas notas. Ambos agentes invocan el modelo con instrucciones diferentes.

En **CrewAI** he definido dos `Agent` y dos `Task`. El investigador dispone de la herramienta `consultar_documentacion`; el redactor no tiene herramientas de consulta. He usado `Process.sequential` y `context=[investigar]` para que la salida de la investigación entre en la tarea de redacción. También compruebo que `prompt_context` contiene literalmente las notas entregadas.

He limitado la investigación a dos documentos oficiales previamente descargados. Investigo sobre su contenido real guardado en `datos/fuentes.json`; no hago una búsqueda abierta ni presento esos documentos como información recién consultada en cada ejecución. Puedo actualizar la copia con `descargar_fuentes.py`.

## Cómo repito la práctica

He usado Python 3.12 y Ollama con `llama3.2:3b`. No necesito una clave de API. Con Ollama instalado y en ejecución, abro una terminal en esta carpeta y ejecuto:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
ollama pull llama3.2:3b
python equipo_langgraph.py
python equipo_crewai.py
python verificar_resultados.py
python -m pytest -q
```

También puedo ejecutar los dos equipos y la verificación en orden con `python ejecutar_todo.py`.

Para volver a descargar las fuentes antes de ejecutar los equipos:

```bash
python descargar_fuentes.py
```

He fijado las dependencias principales en `requirements.txt` y he guardado el entorno completo probado en `requirements-lock.txt`. Puedo instalar ese archivo con `pip install -r requirements-lock.txt` en Python 3.12; algunas dependencias pueden variar según el sistema operativo.

Puedo seleccionar otro modelo ya instalado con `OLLAMA_MODEL` y otro servidor con `OLLAMA_URL`. Si cambio el modelo, dejo de reproducir exactamente la configuración de esta entrega. Temperatura cero reduce la variación, pero no garantiza una salida idéntica en todos los entornos.

## Dónde observo el traspaso

He guardado en cada carpeta de resultados las notas, el resumen, las métricas y `traza.json`. En LangGraph comparo `notas` con `notas_recibidas`. En CrewAI conservo además el contexto efectivo de la tarea redactora. Registro la verificación de ese contexto después de terminar la ejecución, no como una medición del instante en que empezó el redactor.

| Archivo                      | Qué he incluido                                              |
| ---------------------------- | ------------------------------------------------------------ |
| `equipo_langgraph.py`        | Mis dos nodos y el estado compartido.                        |
| `equipo_crewai.py`           | Mis dos roles, tareas y dependencia de contexto.             |
| `comun.py`                   | Mi tarea, instrucciones, lectura de documentos y validación. |
| `datos/fuentes.json`         | Los extractos originales, las URLs y la fecha de descarga.   |
| `resultados/langgraph/`      | Las notas, el resumen y las evidencias del primer equipo.    |
| `resultados/crewai/`         | Las notas, el resumen y las evidencias del segundo equipo.   |
| `SALIDA_FINAL.md`            | Los dos resúmenes originales reunidos para la entrega.       |
| `resultados/comparativa.md`  | Las medidas de las ejecuciones y mi comparación.             |
| `resultados/revision.md`     | Mi revisión posterior del contenido y sus imprecisiones.     |
| `tests/test_coordinacion.py` | Mis pruebas de coordinación y casos de error.                |

## Qué compruebo y qué límites reconozco

He añadido comprobaciones para impedir que el redactor continúe sin notas con ambas fuentes y para rechazar resúmenes sin el formato, la extensión o las citas exigidas. Permito hasta dos correcciones del redactor si falla el formato. Si falla la descarga, el modelo o se agotan las correcciones, la ejecución muestra el error: no sustituyo la respuesta por un texto preparado.

Mis pruebas automáticas verifican el orden del grafo, la transmisión literal de las notas, las dependencias de CrewAI y el rechazo de entradas incompletas. En las pruebas de LangGraph uso un modelo simulado para comprobar el flujo; las salidas entregadas proceden de ejecuciones separadas con Ollama real.

Las métricas de formato no demuestran que todas las afirmaciones sean correctas. He revisado también los resúmenes frente a los documentos y he recogido las imprecisiones detectadas en `resultados/revision.md`. Mi comparación corresponde a una tarea y a una ejecución válida por framework; no la interpreto como una clasificación general de velocidad o calidad.

## Mis dos frases sobre los frameworks

He usado LangGraph porque me permite definir de forma explícita el estado compartido y el traspaso del investigador al redactor.
He implementado el mismo equipo en CrewAI porque puedo expresar los roles y conectar sus tareas mediante contexto con una estructura sencilla.
