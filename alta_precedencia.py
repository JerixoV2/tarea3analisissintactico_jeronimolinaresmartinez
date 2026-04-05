class Node:

    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def parse(tokens):

    stack = []
    i = 0

    # resolver primero *
    while i < len(tokens):

        if tokens[i] == "*":
            left = stack.pop()
            right = Node(tokens[i+1])
            stack.append(Node("*", left, right))
            i += 2
        else:
            stack.append(Node(tokens[i]))
            i += 1

    # luego +
    node = stack[0]
    i = 1

    while i < len(stack):
        op = stack[i].value
        right = stack[i+1]
        node = Node(op, node, right)
        i += 2

    return node


def print_tree(node):

    if node.left and node.right:
        return f"({print_tree(node.left)} {node.value} {print_tree(node.right)})"
    return node.value


expr = ["a", "+", "b", "*", "c"]

tree = parse(expr)

print("Tipo: Alta Precedencia (* sobre +)")
print("Expresion:", " ".join(expr))
print("Arbol:", print_tree(tree))
