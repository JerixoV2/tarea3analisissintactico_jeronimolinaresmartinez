# comparador.py
# Compara asociatividad izquierda, derecha y precedencia

import time


class Node:

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def print_tree(node):

    if node.left and node.right:
        return f"({print_tree(node.left)} {node.value} {print_tree(node.right)})"
    return node.value


# -----------------------------
# Asociatividad izquierda
# -----------------------------
def asociatividad_izquierda(tokens):

    node = Node(tokens[0])
    i = 1

    while i < len(tokens):
        op = tokens[i]
        right = Node(tokens[i+1])
        node = Node(op, node, right)
        i += 2

    return node


# -----------------------------
# Asociatividad derecha
# -----------------------------
def asociatividad_derecha(tokens):

    def build(i):

        left = Node(tokens[i])

        if i + 1 >= len(tokens):
            return left, i

        op = tokens[i+1]
        right, j = build(i+2)

        return Node(op, left, right), j

    tree, _ = build(0)
    return tree


# -----------------------------
# Alta precedencia
# -----------------------------
def alta_precedencia(tokens):

    stack = []
    i = 0

    while i < len(tokens):

        if tokens[i] == "*":
            left = stack.pop()
            right = Node(tokens[i+1])
            stack.append(Node("*", left, right))
            i += 2
        else:
            stack.append(Node(tokens[i]))
            i += 1

    node = stack[0]
    i = 1

    while i < len(stack):
        op = stack[i].value
        right = stack[i+1]
        node = Node(op, node, right)
        i += 2

    return node


# -----------------------------
# Baja precedencia
# -----------------------------
def baja_precedencia(tokens):

    node = Node(tokens[0])
    i = 1

    while i < len(tokens):
        op = tokens[i]
        right = Node(tokens[i+1])
        node = Node(op, node, right)
        i += 2

    return node


# -----------------------------
# Medición de tiempo
# -----------------------------
def medir(func, tokens, repeticiones=10000):

    inicio = time.perf_counter()

    for _ in range(repeticiones):
        func(tokens)

    fin = time.perf_counter()

    return (fin - inicio) / repeticiones


def ejecutar_prueba(nombre, funcion, expr):

    tokens = expr.split()

    tree = funcion(tokens)

    tiempo = medir(funcion, tokens)

    resultado = print_tree(tree)

    return {
        "nombre": nombre,
        "expresion": expr,
        "resultado": resultado,
        "tiempo": tiempo
    }


# -----------------------------
# Programa principal
# -----------------------------
def main():

    pruebas = []

    pruebas.append(
        ejecutar_prueba(
            "Asociatividad Izquierda",
            asociatividad_izquierda,
            "a - b - c"
        )
    )

    pruebas.append(
        ejecutar_prueba(
            "Asociatividad Derecha",
            asociatividad_derecha,
            "a ^ b ^ c"
        )
    )

    pruebas.append(
        ejecutar_prueba(
            "Alta Precedencia",
            alta_precedencia,
            "a + b * c"
        )
    )

    pruebas.append(
        ejecutar_prueba(
            "Baja Precedencia",
            baja_precedencia,
            "a * b + c"
        )
    )

    print("\nRESULTADOS\n")

    for p in pruebas:
        print("Algoritmo :", p["nombre"])
        print("Expresion :", p["expresion"])
        print("Arbol     :", p["resultado"])
        print("Tiempo    :", f"{p['tiempo']:.10f} segundos")
        print()


    print("TABLA COMPARATIVA\n")

    print("{:<25} {:<20} {:<15}".format(
        "Algoritmo",
        "Resultado",
        "Tiempo"
    ))

    print("-"*65)

    for p in pruebas:
        print("{:<25} {:<20} {:<15}".format(
            p["nombre"],
            p["resultado"],
            f"{p['tiempo']:.10f}"
        ))


if __name__ == "__main__":
    main()
