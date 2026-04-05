# Comparación de Asociatividad y Precedencia en Gramáticas


## Objetivo del proyecto

Este proyecto demuestra de forma simple y práctica cómo:

* la **asociatividad**
* la **precedencia**
* y la **estructura de la gramática**

afectan directamente la interpretación de expresiones en un lenguaje de programación.

Sirve como una introducción básica a conceptos utilizados en:

* compiladores
* análisis sintáctico
* diseño de lenguajes de programación.


## Introducción

En el diseño de **lenguajes de programación y compiladores**, las expresiones matemáticas o lógicas deben interpretarse de forma precisa. Dos conceptos fundamentales que determinan cómo se evalúan las expresiones son:

* **Asociatividad**
* **Precedencia de operadores**

Este proyecto implementa **cuatro algoritmos simples en Python** para demostrar cómo estos conceptos afectan la construcción de un **árbol sintáctico**. Posteriormente, un programa adicional compara su comportamiento y rendimiento.

El objetivo es observar cómo diferentes reglas de gramática generan **distintas estructuras de árbol para expresiones similares**, lo cual refleja directamente cómo un compilador o intérprete decidiría evaluar la expresión.

---

# Conceptos teóricos

## Árbol de sintaxis

Un **árbol de sintaxis** (Syntax Tree o AST - Abstract Syntax Tree) representa la estructura jerárquica de una expresión.

Ejemplo de expresión:

```
a + b * c
```

Si `*` tiene mayor precedencia que `+`, el árbol será:

```
      +
     / \
    a   *
       / \
      b   c
```

Esto indica que primero se evalúa:

```
b * c
```

y luego:

```
a + resultado
```

---

## Asociatividad

La **asociatividad** determina cómo se agrupan operadores del mismo tipo.

### Asociatividad izquierda

Los operadores se agrupan **de izquierda a derecha**.

Ejemplo:

```
a - b - c
```

Se interpreta como:

```
(a - b) - c
```

Árbol:

```
     -
    / \
   -   c
  / \
 a   b
```

---

### Asociatividad derecha

Los operadores se agrupan **de derecha a izquierda**.

Ejemplo:

```
a ^ b ^ c
```

Se interpreta como:

```
a ^ (b ^ c)
```

Árbol:

```
     ^
    / \
   a   ^
      / \
     b   c
```

Este tipo de asociatividad es común en operadores como **exponenciación**.

---

## Precedencia

La **precedencia** determina qué operador se evalúa primero cuando hay operadores diferentes.

Ejemplo:

```
a + b * c
```

Debido a la precedencia de `*` sobre `+`, la evaluación es:

```
a + (b * c)
```

---

# Estructura del proyecto

```
.
├── asociatividad_izquierda.py
├── asociatividad_derecha.py
├── alta_precedencia.py
├── baja_precedencia.py
├── comparador.py
└── README.md
```

Cada archivo implementa un algoritmo específico para analizar una expresión.

---

# Estructura básica del código

Todos los algoritmos utilizan la misma estructura base.

## Clase Node

Todos los programas utilizan una clase simple para representar nodos del árbol.

```python
class Node:

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
```

### Explicación

Cada nodo contiene:

* **value** → operador o identificador
* **left** → subárbol izquierdo
* **right** → subárbol derecho

Esto permite construir la representación jerárquica de la expresión.

---

## Función para imprimir el árbol

```python
def print_tree(node):

    if node.left and node.right:
        return f"({print_tree(node.left)} {node.value} {print_tree(node.right)})"
    return node.value
```

Esta función realiza un recorrido **recursivo** del árbol para reconstruir la expresión con paréntesis que reflejen la estructura sintáctica.

---

# Algoritmo 1: Asociatividad izquierda

Archivo:

```
asociatividad_izquierda.py
```

Expresión analizada:

```
a - b - c
```

### Funcionamiento

El algoritmo recorre los tokens de izquierda a derecha y construye el árbol de forma incremental.

Cada vez que encuentra un operador:

1. El nodo actual se convierte en hijo izquierdo.
2. El nuevo operando se convierte en hijo derecho.

Resultado:

```
((a - b) - c)
```

Esto demuestra la **asociatividad izquierda**, donde la evaluación ocurre desde el inicio de la expresión.

Complejidad temporal aproximada:

```
O(n)
```

porque la expresión se recorre una sola vez.

---

# Algoritmo 2: Asociatividad derecha

Archivo:

```
asociatividad_derecha.py
```

Expresión analizada:

```
a ^ b ^ c
```

### Funcionamiento

Este algoritmo utiliza **recursión** para construir el árbol desde el final de la expresión.

La idea es:

1. Tomar el primer operando.
2. Construir recursivamente el subárbol derecho.

Resultado:

```
(a ^ (b ^ c))
```

Este comportamiento es característico de operadores como:

* exponenciación
* asignaciones encadenadas

---

# Algoritmo 3: Alta precedencia

Archivo:

```
alta_precedencia.py
```

Expresión analizada:

```
a + b * c
```

### Funcionamiento

El algoritmo se divide en dos fases:

### Fase 1

Resuelve primero los operadores de **mayor precedencia (`*`)**.

Esto se hace utilizando una pila temporal.

### Fase 2

Luego procesa los operadores restantes (`+`).

Resultado:

```
(a + (b * c))
```

Esto refleja correctamente las reglas aritméticas tradicionales.

---

# Algoritmo 4: Baja precedencia

Archivo:

```
baja_precedencia.py
```

Expresión analizada:

```
a * b + c
```

### Funcionamiento

Este algoritmo **no distingue precedencia**.

Simplemente evalúa de izquierda a derecha.

Resultado:

```
((a * b) + c)
```

Esto demuestra cómo cambiar las reglas de precedencia puede alterar completamente la estructura del árbol.

---

# Comparador de algoritmos

Archivo:

```
comparador.py
```

Este script ejecuta todos los algoritmos y mide su **tiempo de ejecución promedio**.

Se utiliza la función:

```python
time.perf_counter()
```

para medir el tiempo con alta precisión.

Cada algoritmo se ejecuta múltiples veces para obtener un promedio más estable.

El comparador imprime:

* algoritmo
* expresión analizada
* árbol generado
* tiempo promedio de ejecución

---

# Dependencias

Este proyecto solo requiere:

* Python 3.x

No utiliza librerías externas.

Verificar versión:

```
python --version
```

---

# Cómo ejecutar el proyecto


Ejecutar los ejemplos individuales:

```
python asociatividad_izquierda.py
python asociatividad_derecha.py
python alta_precedencia.py
python baja_precedencia.py
```

Ejecutar el comparador:

```
python comparador.py
```

---

# Ejemplo de salida del comparador

```
Algoritmo : Asociatividad Izquierda
Expresion : a - b - c
Arbol     : ((a - b) - c)

Algoritmo : Asociatividad Derecha
Expresion : a ^ b ^ c
Arbol     : (a ^ (b ^ c))

Algoritmo : Alta Precedencia
Expresion : a + b * c
Arbol     : (a + (b * c))

Algoritmo : Baja Precedencia
Expresion : a * b + c
Arbol     : ((a * b) + c)
```

---

# Conclusiones

Después de ejecutar todos los algoritmos se pueden observar varias conclusiones importantes.

### 1. La asociatividad cambia la estructura del árbol

Aunque la expresión sea la misma, la forma en que se agrupan los operadores modifica completamente el árbol sintáctico.

Ejemplo:

```
(a - b) - c
```

vs

```
a - (b - c)
```

---

### 2. La precedencia controla qué operación se evalúa primero

Cuando hay operadores diferentes, la precedencia determina la jerarquía del árbol.

Ejemplo:

```
a + b * c
```

siempre generará un subárbol para `b * c`.

---

### 3. La estructura de la gramática define la semántica del lenguaje

Los compiladores utilizan gramáticas formales para decidir cómo interpretar expresiones.

Cambiar la gramática puede cambiar completamente el significado de un programa.

---

### 4. Todos los algoritmos tienen complejidad lineal

Cada algoritmo recorre la lista de tokens una sola vez, por lo que su complejidad es:

```
O(n)
```

Esto es adecuado para analizadores sintácticos simples.

---

### 5. El árbol sintáctico refleja exactamente la forma en que se evaluará la expresión

Esto es fundamental en:

* compiladores
* intérpretes
* evaluadores de expresiones
* análisis de código fuente

---
