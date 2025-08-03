import matplotlib.pyplot as plt
import numpy as np

def draw_pythagoras_tree(ax, x, y, length, angle, depth, max_depth):
    """
    Рекурсивно малює фрактал "Дерево Піфагора".
    ax: matplotlib.axes
    (x, y): координати нижньої лівої точки квадрату
    length: довжина сторони поточного квадрату
    angle: кут повороту квадрату (у радіанах)
    depth: поточний рівень рекурсії
    max_depth: максимальна глибина рекурсії
    """
    # Обхід до кінця рекурсії
    if depth > max_depth:
        return

    # Обчислюємо вершини квадрату
    corners = []
    for dx, dy in [(0, 0), (length, 0), (length, length), (0, length)]:
        rx = x + dx * np.cos(angle) - dy * np.sin(angle)
        ry = y + dx * np.sin(angle) + dy * np.cos(angle)
        corners.append((rx, ry))

    # Малюємо квадрат
    square = plt.Polygon(corners, closed=True, edgecolor='brown', facecolor='green', alpha=0.6)
    ax.add_patch(square)

    # Якщо досягли глибини, зупиняємось
    if depth == max_depth:
        return

    # Довжина сторони для наступних квадратів
    new_len = length * np.cos(np.pi / 4)

    # Вершини для подальших гілок
    top_left = corners[3]
    top_right = corners[2]

    # Ліва гілка: повертаємо на +45°
    draw_pythagoras_tree(ax, top_left[0], top_left[1], new_len, angle + np.pi/4, depth + 1, max_depth)
    # Права гілка: повертаємо на -45°
    draw_pythagoras_tree(ax, top_right[0], top_right[1], new_len, angle - np.pi/4, depth + 1, max_depth)

if __name__ == '__main__':
    try:
        max_depth = int(input('Введіть рівень рекурсії (наприклад, 5): '))
    except ValueError:
        print('Будь ласка, введіть ціле число.')
        exit(1)

    fig, ax = plt.subplots()
    ax.set_aspect('equal')
    ax.axis('off')

    # Початковий квадрат
    draw_pythagoras_tree(ax, x=0.0, y=0.0, length=1.0, angle=0.0, depth=0, max_depth=max_depth)

    # Налаштування меж
    margin = 1.5
    ax.set_xlim(-margin, margin * 2)
    ax.set_ylim(0, margin * 2)

    plt.show()