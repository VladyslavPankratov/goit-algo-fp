def greedy_algorithm(items: dict, budget: int):
    """
    Жадібний алгоритм: сортує страви за співвідношенням calories/cost у спадаючому порядку
    і бере їх, поки не вичерпає бюджет.
    Повертає список вибраних страв та сумарні витрати і калорії.
    """
    # Створимо список кортежів (name, cost, calories, ratio)
    item_list = [
        (name, data["cost"], data["calories"], data["calories"] / data["cost"])
        for name, data in items.items()
    ]
    # Сортуємо за ratio (калорії/вартість), від найбільшого до найменшого
    item_list.sort(key=lambda x: x[3], reverse=True)

    chosen = []
    total_cost = 0
    total_cal = 0

    for name, cost, cal, _ in item_list:
        if total_cost + cost <= budget:
            chosen.append(name)
            total_cost += cost
            total_cal += cal

    return chosen, total_cost, total_cal


def dynamic_programming(items: dict, budget: int):
    """
    Класичний 0-1 рюкзак (knapsack) для максимізації калорій при обмеженому бюджеті.
    Будує dp-таблицю розміром (n+1)×(budget+1) та повертає оптимальний набір.
    """
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    cals = [items[n]["calories"] for n in names]
    n = len(names)

    # dp[i][b] = макс. калорійність, використовуючи перші i предметів і бюджет b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Заповнюємо таблицю
    for i in range(1, n + 1):
        cost_i = costs[i - 1]
        cal_i = cals[i - 1]
        for b in range(budget + 1):
            # якщо не беремо і-тий
            dp[i][b] = dp[i - 1][b]
            # якщо беремо, якщо вміщається в бюджет
            if b >= cost_i:
                val = dp[i - 1][b - cost_i] + cal_i
                if val > dp[i][b]:
                    dp[i][b] = val

    # Відновлюємо набір із таблиці
    b = budget
    chosen = []
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            # значить i-ий предмет узятий
            chosen.append(names[i - 1])
            b -= costs[i - 1]

    chosen.reverse()
    total_cal = dp[n][budget]
    total_cost = sum(items[name]["cost"] for name in chosen)

    return chosen, total_cost, total_cal


if __name__ == "__main__":
    items = {
        "pizza":    {"cost": 50, "calories": 300},
        "hamburger":{"cost": 40, "calories": 250},
        "hot-dog":  {"cost": 30, "calories": 200},
        "pepsi":    {"cost": 10, "calories": 100},
        "cola":     {"cost": 15, "calories": 220},
        "potato":   {"cost": 25, "calories": 350}
    }
    budget = 100

    # Жадібний підхід
    greedy_choice, greedy_cost, greedy_cal = greedy_algorithm(items, budget)
    print("Greedy algorithm:")
    print(f"  Chosen items: {greedy_choice}")
    print(f"  Total cost:   {greedy_cost}")
    print(f"  Total calories: {greedy_cal}\n")

    # Динамічне програмування
    dp_choice, dp_cost, dp_cal = dynamic_programming(items, budget)
    print("Dynamic programming:")
    print(f"  Chosen items: {dp_choice}")
    print(f"  Total cost:   {dp_cost}")
    print(f"  Total calories: {dp_cal}")
