import uuid
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import heapq
from collections import deque
import time

# Подібна до попередньої реалізації дерева з Node
class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.id = str(uuid.uuid4())

# Створення дерева з купи для прикладу
import heapq

def build_heap_tree(heap_list, index=0):
    if index >= len(heap_list):
        return None
    node = Node(heap_list[index])
    node.left = build_heap_tree(heap_list, 2*index+1)
    node.right = build_heap_tree(heap_list, 2*index+2)
    return node

# Переносимо в NetworkX-граф для малювання

def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node:
        graph.add_node(node.id)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            pos[node.left.id] = (x - 1/(2**layer), y - 1)
            add_edges(graph, node.left, pos, x - 1/(2**layer), y - 1, layer+1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            pos[node.right.id] = (x + 1/(2**layer), y - 1)
            add_edges(graph, node.right, pos, x + 1/(2**layer), y - 1, layer+1)
    return graph

# Функція для генерації палітри кольорів у шістнадцятковому форматі

def generate_colors(n, cmap_name='viridis'):
    cmap = plt.get_cmap(cmap_name)
    return [mcolors.to_hex(cmap(i/(n-1))) for i in range(n)]

# Візуалізація обходу

def visualize_traversal(root, method='bfs', pause=1.0):
    # Створюємо граф
    tree = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(tree, root, pos)

    # Отримуємо порядок обходу
    order = []
    if method == 'bfs':
        queue = deque([root])
        while queue:
            node = queue.popleft()
            order.append(node.id)
            if node.left: queue.append(node.left)
            if node.right: queue.append(node.right)
    else:  # dfs
        stack = [root]
        while stack:
            node = stack.pop()
            order.append(node.id)
            # Додаємо праву, потім ліву, щоб обійти ліворуч першою
            if node.right: stack.append(node.right)
            if node.left: stack.append(node.left)

    # Генеруємо кольори
    colors = generate_colors(len(order), cmap_name='plasma')
    node_colors = {nid: '#CCCCCC' for nid in tree.nodes()}  # початковий сірий

    # Початкове малювання
    plt.ion()
    fig, ax = plt.subplots(figsize=(8, 6))
    for step, nid in enumerate(order):
        node_colors[nid] = colors[step]
        ax.clear()
        nx.draw(tree, pos, labels={n: '' for n in tree.nodes()},
                node_color=[node_colors[n] for n in tree.nodes()],
                node_size=800, with_labels=False)
        # Додаємо значення вузлів поверх кольорів
        for n, data in tree.nodes(data=True):
            x, y = pos[n]
            val = next((nd.val for nd in [root] if nd.id == n), None)
            ax.text(x, y, val if val is not None else '', ha='center', va='center', color='white')
        ax.set_title(f"{method.upper()} step {step+1}/{len(order)}")
        plt.pause(pause)
    plt.ioff()
    plt.show()

if __name__ == '__main__':
    # Приклад: купа
    values = [35, 12, 43, 8, 20, 50, 30, 5]
    heapq.heapify(values)
    root = build_heap_tree(values)

    # Візуалізуємо BFS
    visualize_traversal(root, method='bfs', pause=1.0)
    # Візуалізуємо DFS
    visualize_traversal(root, method='dfs', pause=1.0)
