import random
import time
import matplotlib.pyplot as plt


RED = "RED"
BLACK = "BLACK"


class Node:
    def __init__(self, key):
        self.key = key
        self.color = RED
        self.left = None
        self.right = None
        self.parent = None


class RedBlackTree:
    def __init__(self):
        self.NIL = Node(0)
        self.NIL.color = BLACK
        self.NIL.left = None
        self.NIL.right = None

        self.root = self.NIL

        self.insert_steps = []
        self.search_steps = []
        self.delete_steps = []

        self.insert_times = []
        self.search_times = []
        self.delete_times = []

    def left_rotate(self, x):
        y = x.right
        x.right = y.left

        if y.left != self.NIL:
            y.left.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.left:
            x.parent.left = y
        else:
            x.parent.right = y

        y.left = x
        x.parent = y

    def right_rotate(self, x):
        y = x.left
        x.left = y.right

        if y.right != self.NIL:
            y.right.parent = x

        y.parent = x.parent

        if x.parent is None:
            self.root = y
        elif x == x.parent.right:
            x.parent.right = y
        else:
            x.parent.left = y

        y.right = x
        x.parent = y

    def insert(self, key):
        start = time.perf_counter()
        steps = 0

        node = Node(key)
        node.parent = None
        node.left = self.NIL
        node.right = self.NIL

        y = None
        x = self.root

        while x != self.NIL:
            y = x
            steps += 1

            if node.key < x.key:
                x = x.left
            else:
                x = x.right

        node.parent = y

        if y is None:
            self.root = node
        elif node.key < y.key:
            y.left = node
        else:
            y.right = node

        if node.parent is None:
            node.color = BLACK
            end = time.perf_counter()

            self.insert_steps.append(steps)
            self.insert_times.append(end - start)
            return

        if node.parent.parent is None:
            end = time.perf_counter()

            self.insert_steps.append(steps)
            self.insert_times.append(end - start)
            return

        self.fix_insert(node)

        end = time.perf_counter()

        self.insert_steps.append(steps)
        self.insert_times.append(end - start)

    def fix_insert(self, k):
        while k.parent.color == RED:

            if k.parent == k.parent.parent.right:
                u = k.parent.parent.left

                if u.color == RED:
                    u.color = BLACK
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    k = k.parent.parent
                else:
                    if k == k.parent.left:
                        k = k.parent
                        self.right_rotate(k)

                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    self.left_rotate(k.parent.parent)

            else:
                u = k.parent.parent.right

                if u.color == RED:
                    u.color = BLACK
                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    k = k.parent.parent
                else:
                    if k == k.parent.right:
                        k = k.parent
                        self.left_rotate(k)

                    k.parent.color = BLACK
                    k.parent.parent.color = RED
                    self.right_rotate(k.parent.parent)

            if k == self.root:
                break

        self.root.color = BLACK

    def search(self, key):
        start = time.perf_counter()
        steps = 0

        node = self.root

        while node != self.NIL:
            steps += 1

            if key == node.key:
                end = time.perf_counter()

                self.search_steps.append(steps)
                self.search_times.append(end - start)

                return node

            if key < node.key:
                node = node.left
            else:
                node = node.right

        end = time.perf_counter()

        self.search_steps.append(steps)
        self.search_times.append(end - start)

        return None

    def minimum(self, node):
        while node.left != self.NIL:
            node = node.left

        return node

    def transplant(self, u, v):
        if u.parent is None:
            self.root = v
        elif u == u.parent.left:
            u.parent.left = v
        else:
            u.parent.right = v

        v.parent = u.parent

    def delete(self, key):
        start = time.perf_counter()
        steps = 0

        z = self.root

        while z != self.NIL:
            steps += 1

            if z.key == key:
                break

            if key < z.key:
                z = z.left
            else:
                z = z.right

        if z == self.NIL:
            return

        y = z
        y_original_color = y.color

        if z.left == self.NIL:
            x = z.right
            self.transplant(z, z.right)

        elif z.right == self.NIL:
            x = z.left
            self.transplant(z, z.left)

        else:
            y = self.minimum(z.right)
            y_original_color = y.color
            x = y.right

            if y.parent == z:
                x.parent = y
            else:
                self.transplant(y, y.right)
                y.right = z.right
                y.right.parent = y

            self.transplant(z, y)
            y.left = z.left
            y.left.parent = y
            y.color = z.color

        if y_original_color == BLACK:
            self.fix_delete(x)

        end = time.perf_counter()

        self.delete_steps.append(steps)
        self.delete_times.append(end - start)

    def fix_delete(self, x):
        while x != self.root and x.color == BLACK:

            if x == x.parent.left:
                s = x.parent.right

                if s.color == RED:
                    s.color = BLACK
                    x.parent.color = RED
                    self.left_rotate(x.parent)
                    s = x.parent.right

                if s.left.color == BLACK and s.right.color == BLACK:
                    s.color = RED
                    x = x.parent

                else:
                    if s.right.color == BLACK:
                        s.left.color = BLACK
                        s.color = RED
                        self.right_rotate(s)
                        s = x.parent.right

                    s.color = x.parent.color
                    x.parent.color = BLACK
                    s.right.color = BLACK
                    self.left_rotate(x.parent)
                    x = self.root

            else:
                s = x.parent.left

                if s.color == RED:
                    s.color = BLACK
                    x.parent.color = RED
                    self.right_rotate(x.parent)
                    s = x.parent.left

                if s.right.color == BLACK and s.left.color == BLACK:
                    s.color = RED
                    x = x.parent

                else:
                    if s.left.color == BLACK:
                        s.right.color = BLACK
                        s.color = RED
                        self.left_rotate(s)
                        s = x.parent.left

                    s.color = x.parent.color
                    x.parent.color = BLACK
                    s.left.color = BLACK
                    self.right_rotate(x.parent)
                    x = self.root

        x.color = BLACK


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

print("СРЕДНИЕ ЗНАЧЕНИЯ\\n")

print("ВСТАВКА")
print("Среднее время:", avg_insert_time)
print("Среднее количество шагов:", avg_insert_steps)

print("\\nПОИСК")
print("Среднее время:", avg_search_time)
print("Среднее количество шагов:", avg_search_steps)

print("\\nУДАЛЕНИЕ")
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
