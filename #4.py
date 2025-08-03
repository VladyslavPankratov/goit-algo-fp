import uuid
import networkx as nx
import matplotlib.pyplot as plt
import heapq

class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def build_heap_tree(heap_list, index=0):
    """
    Рекурсивно будує бінарне дерево з купи, представленої списком heap_list.
    Повертає корінь піддерева з індексу index або None.
    """
    if index >= len(heap_list):
        return None
    node = Node(heap_list[index])
    left_idx = 2 * index + 1
    right_idx = 2 * index + 2
    node.left = build_heap_tree(heap_list, left_idx)
    node.right = build_heap_tree(heap_list, right_idx)
    return node


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / (2 ** layer)
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / (2 ** layer)
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_heap_networkx(heap_list):
    """
    Створює й відображає візуалізацію бінарної купи через NetworkX.
    """
    # Перетворюємо список у дерево вузлів
    root = build_heap_tree(heap_list)

    # Створюємо граф та позиції
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    # Підготовка кольорів і міток
    colors = [data['color'] for _, data in tree.nodes(data=True)]
    labels = {node: data['label'] for node, data in tree.nodes(data=True)}

    # Малювання
    plt.figure(figsize=(10, 6))
    nx.draw(tree, pos, labels=labels, arrows=False,
            node_size=1200, node_color=colors, font_size=10)
    plt.title('Візуалізація бінарної купи (heap)')
    plt.axis('off')
    plt.show()


if __name__ == '__main__':
    # Приклад: створюємо купу з випадкового списку
    values = [35, 12, 43, 8, 20, 50, 30, 5]
    heapq.heapify(values)
    print("Heap list:", values)
    draw_heap_networkx(values)
