# Mi salida final · Sesión 14

He ejecutado dos agentes especializados con Llama 3.2 de 3B en Ollama local. Conservo a continuación las salidas originales de ambos equipos; mi revisión posterior está en [resultados/revision.md](resultados/revision.md).

# Mi equipo en LangGraph

## Diferencias

Como programador, es importante entender las diferencias entre listas y tuplas en Python. Según [1], una lista es un tipo de dato mutable que puede contener valores de diferentes tipos, mientras que una tupla es un tipo de dato inmutable que también puede contener valores de diferentes tipos. Ambos se pueden utilizar para almacenar secuencias de datos.

## Mi elección

En mi experiencia como programador, prefiero utilizar listas cuando necesito almacenar y modificar datos dinámicamente. Por ejemplo: `mi_lista = [1, 2, 3]` y luego `mi_lista.append(4)` para agregar un nuevo elemento. En cambio, prefiero utilizar tuplas cuando necesito almacenar una secuencia de datos inmutable, como en el caso de una tupla con elementos constantes: `(1, 2, 3)`. Según [2], las tuplas son especialmente útiles cuando se necesita garantizar la integridad de los datos. Por ejemplo: `mi_tupla = (1, 2, 3)` y luego intentar agregar un nuevo elemento con `mi_tupla[0] = 4`, lo que daría error.

### Fuentes consultadas

[1] Listas en Python 3.12: https://docs.python.org/3.12/tutorial/introduction.html#lists
[2] Tuplas y secuencias en Python 3.12: https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences

# Mi equipo en CrewAI

## Diferencias
En Python, las listas y tuplas son dos tipos de secuencias que se utilizan para almacenar y manipular datos. A continuación, se presentan las principales diferencias entre ellas: Las listas son mutables, lo que significa que se pueden modificar después de ser creadas, mientras que las tuplas son inmutables, lo que significa que no se pueden modificar una vez creadas.

## Mi elección
En mi experiencia como programador en Python, utilizo listas cuando se necesita almacenar y manipular datos que pueden cambiar, como en el caso de una lista de compras o una lista de valores que se van actualizando. Por otro lado, utilizo tuplas cuando se necesita almacenar y manipular datos que no deben cambiar, como en el caso de un registro de datos o una tupla de coordenadas. [1] Las listas son secuencias mutables, lo que significa que se pueden agregar o eliminar elementos después de su creación. [2]

### Fuentes consultadas

[1] Listas en Python 3.12: https://docs.python.org/3.12/tutorial/introduction.html#lists
[2] Tuplas y secuencias en Python 3.12: https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences

# Mis dos frases sobre los frameworks

He usado LangGraph porque me permite definir de forma explícita el estado compartido y el traspaso del investigador al redactor.
He implementado el mismo equipo en CrewAI porque puedo expresar los roles y conectar sus tareas mediante contexto con una estructura sencilla.
