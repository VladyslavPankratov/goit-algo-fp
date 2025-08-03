import heapq
import matplotlib.pyplot as plt


def draw_heap(heap_list):
    """
    Візуалізує бінарну купу (повний бінарний дерево) із списку heap_list.
    heap_list: список, підпорядкований властивостям heapq.
    """
    n = len(heap_list)
    if n == 0:
        print("Heap is empty")
        return

    # Визначимо рівень для кожного індексу
    levels = {}
    for i in range(n):
        level = i.bit_length()  # level 1-based: корінь має bit_length=1
        levels.setdefault(level, []).append(i)

    # Встановимо координати вузлів
    coords = {}
    max_level = max(levels.keys())
    for level, indices in levels.items():
        count = len(indices)
        # Розподіляємо по горизонталі від 0 до 1
        xs = [i / (count - 1) if count > 1 else 0.5 for i in range(count)]
        y = max_level - level
        for idx, x in zip(indices, xs):
            coords[idx] = (x, y)

    # Малюємо
    fig, ax = plt.subplots()
    ax.axis('off')

    # Малюємо ребра
    for i in range(n):
        x, y = coords[i]
        left = 2*i + 1
        right = 2*i + 2
        for child in (left, right):
            if child < n:
                cx, cy = coords[child]
                ax.plot([x, cx], [y, cy], 'k-')

    # Малюємо вузли та підписи
    for i, value in enumerate(heap_list):
        x, y = coords[i]
        circle = plt.Circle((x, y), 0.03, fill=True, color='skyblue', ec='black')
        ax.add_patch(circle)
        ax.text(x, y, str(value), ha='center', va='center')

    ax.set_xlim(-0.1, 1.1)
    ax.set_ylim(-1, max_level + 0.5)
    ax.set_aspect('equal')
    plt.show()


if __name__ == '__main__':
    values = [35, 12, 43, 8, 20, 50, 30, 5]
    heapq.heapify(values)
    print("Heap list:", values)
    draw_heap(values)
