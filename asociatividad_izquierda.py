class Node:

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def parse(tokens):

    node = Node(tokens[0])
    i = 1

    while i < len(tokens):
        op = tokens[i]
        right = Node(tokens[i+1])
        node = Node(op, node, right)
        i += 2

    return node


def print_tree(node):

    if node.left and node.right:
        return f"({print_tree(node.left)} {node.value} {print_tree(node.right)})"
    return node.value


expr = ["a", "-", "b", "-", "c"]

tree = parse(expr)

print("Tipo: Asociatividad Izquierda")
print("Expresion:", " ".join(expr))
print("Arbol:", print_tree(tree))
