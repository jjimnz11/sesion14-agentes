## Diferencias

Como programador, es importante entender las diferencias entre listas y tuplas en Python. Según [1], una lista es un tipo de dato mutable que puede contener valores de diferentes tipos, mientras que una tupla es un tipo de dato inmutable que también puede contener valores de diferentes tipos. Ambos se pueden utilizar para almacenar secuencias de datos.

## Mi elección

En mi experiencia como programador, prefiero utilizar listas cuando necesito almacenar y modificar datos dinámicamente. Por ejemplo: `mi_lista = [1, 2, 3]` y luego `mi_lista.append(4)` para agregar un nuevo elemento. En cambio, prefiero utilizar tuplas cuando necesito almacenar una secuencia de datos inmutable, como en el caso de una tupla con elementos constantes: `(1, 2, 3)`. Según [2], las tuplas son especialmente útiles cuando se necesita garantizar la integridad de los datos. Por ejemplo: `mi_tupla = (1, 2, 3)` y luego intentar agregar un nuevo elemento con `mi_tupla[0] = 4`, lo que daría error.

### Fuentes consultadas

[1] Listas en Python 3.12: https://docs.python.org/3.12/tutorial/introduction.html#lists
[2] Tuplas y secuencias en Python 3.12: https://docs.python.org/3.12/tutorial/datastructures.html#tuples-and-sequences
