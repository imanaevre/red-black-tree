import random
import matplotlib.pyplot as plt

from red_black_tree import RedBlackTree


if __name__ == "__main__":
    # =========================
    # Генерация данных
    # =========================

    data = random.sample(range(1, 100000), 10000)

    with open("input_data.txt", "w") as f:
        for num in data:
            f.write(str(num) + "\\n")


    # =========================
    # Создание дерева
    # =========================

    tree = RedBlackTree()


    # =========================
    # Вставка
    # =========================

    for num in data:
        tree.insert(num)


    # =========================
    # Поиск
    # =========================

    search_values = random.sample(data, 100)

    for value in search_values:
        tree.search(value)


    # =========================
    # Удаление
    # =========================

    delete_values = random.sample(data, 1000)

    for value in delete_values:
        tree.delete(value)


    # =========================
    # Средние значения
    # =========================

    avg_insert_time = sum(tree.insert_times) / len(tree.insert_times)
    avg_insert_steps = sum(tree.insert_steps) / len(tree.insert_steps)

    avg_search_time = sum(tree.search_times) / len(tree.search_times)
    avg_search_steps = sum(tree.search_steps) / len(tree.search_steps)

    avg_delete_time = sum(tree.delete_times) / len(tree.delete_times)
    avg_delete_steps = sum(tree.delete_steps) / len(tree.delete_steps)

    print("СРЕДНИЕ ЗНАЧЕНИЯ\n")

    print("ВСТАВКА")
    print("Среднее время:", avg_insert_time)
    print("Среднее количество шагов:", avg_insert_steps)

    print("\nПОИСК")
    print("Среднее время:", avg_search_time)
    print("Среднее количество шагов:", avg_search_steps)

    print("\nУДАЛЕНИЕ")
    print("Среднее время:", avg_delete_time)
    print("Среднее количество шагов:", avg_delete_steps)


    # =========================
    # Графики
    # =========================

    plt.figure(figsize=(10, 5))
    plt.plot(tree.insert_steps, label="Вставка")
    plt.plot(range(len(tree.search_steps)), tree.search_steps, label="Поиск")
    plt.plot(range(len(tree.delete_steps)), tree.delete_steps, label="Удаление")

    plt.xlabel("Номер операции")
    plt.ylabel("Количество шагов")
    plt.title("Сравнение количества шагов")
    plt.legend()
    plt.grid()

    plt.show()


    plt.figure(figsize=(10, 5))
    plt.plot(tree.insert_times, label="Вставка")
    plt.plot(range(len(tree.search_times)), tree.search_times, label="Поиск")
    plt.plot(range(len(tree.delete_times)), tree.delete_times, label="Удаление")

    plt.xlabel("Номер операции")
    plt.ylabel("Время выполнения")
    plt.title("Сравнение времени выполнения")
    plt.legend()
    plt.grid()

    plt.show()
