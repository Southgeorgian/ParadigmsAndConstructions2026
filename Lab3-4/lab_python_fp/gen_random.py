from random import randint


def gen_random(num_count, begin, end):
    """Выдаёт num_count случайных целых чисел от begin до end."""
    for _ in range(num_count):
        yield randint(begin, end)


if __name__ == "__main__":
    print("Пять чисел от 1 до 3")
    print(list(gen_random(5, 1, 3)))

    print("Четыре числа от -5 до 5")
    print(list(gen_random(4, -5, 5)))

    print("Совпадающие границы")
    print(list(gen_random(3, 7, 7)))

    print("Нулевое количество")
    print(list(gen_random(0, 1, 3)))
