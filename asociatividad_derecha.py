class Node:

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def parse(tokens):

    def build(i):

        left = Node(tokens[i])

        if i + 1 >= len(tokens):
            return left, i

        op = tokens[i+1]
        right, j = build(i+2)

        return Node(op, left, right), j

    tree, _ = build(0)
    return tree


def print_tree(node):

    if node.left and node.right:
        return f"({print_tree(node.left)} {node.value} {print_tree(node.right)})"
    return node.value


expr = ["a", "^", "b", "^", "c"]

tree = parse(expr)

print("Tipo: Asociatividad Derecha")
print("Expresion:", " ".join(expr))
print("Arbol:", print_tree(tree))
