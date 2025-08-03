class Node:
    """Стовпець однозв'язного списку"""
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

    def __repr__(self):
        return f"Node({self.value})"


def reverse_linked_list(head):
    """
    Реверсує однозв'язний список, змінюючи напрямок посилань.
    Повертає нову голову списку.
    """
    prev = None
    curr = head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt
    return prev


def merge_two_sorted_lists(l1, l2):
    """
    Об'єднує два відсортовані списки та повертає голову нового відсортованого списку.
    """
    dummy = Node(0)
    tail = dummy

    a, b = l1, l2
    while a and b:
        if a.value <= b.value:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next

    # Приєднати залишки
    tail.next = a or b
    return dummy.next


def merge_sort(head):
    """
    Сортування однозв'язного списку методом "розділяй і володарюй" (злиттям).
    Повертає голову нового відсортованого списку.
    """
    if not head or not head.next:
        return head

    # Знаходимо середину
    slow, fast = head, head.next
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next

    mid = slow.next
    slow.next = None

    # Рекурсивно сортуємо обидві половини
    left = merge_sort(head)
    right = merge_sort(mid)

    # Зливаємо
    return merge_two_sorted_lists(left, right)

# Приклад використання
if __name__ == "__main__":
    # Формуємо список: 4 -> 2 -> 5 -> 1 -> 3
    values = [4, 2, 5, 1, 3]
    head = None
    for v in reversed(values):
        head = Node(v, head)

    print("Початковий список:")
    curr = head
    while curr:
        print(curr.value, end=" -> ")
        curr = curr.next
    print("None")

    # Реверсування
    head = reverse_linked_list(head)
    print("Реверсований список:")
    curr = head
    while curr:
        print(curr.value, end=" -> ")
        curr = curr.next
    print("None")

    # Сортування
    head = merge_sort(head)
    print("Відсортований список:")
    curr = head
    while curr:
        print(curr.value, end=" -> ")
        curr = curr.next
    print("None")

    # Об'єднання двох відсортованих списків
    # Приклад: [1,3,5] та [2,4,6]
    l1_vals = [1, 3, 5]
    l2_vals = [2, 4, 6]
    l1 = None
    l2 = None
    for v in reversed(l1_vals):
        l1 = Node(v, l1)
    for v in reversed(l2_vals):
        l2 = Node(v, l2)

    merged = merge_two_sorted_lists(l1, l2)
    print("Об'єднаний відсортований список:")
    curr = merged
    while curr:
        print(curr.value, end=" -> ")
        curr = curr.next
    print("None")
