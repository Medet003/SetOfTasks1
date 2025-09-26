def infinite_cycle(lst):
    while True:
        for item in lst:
            yield item


if __name__ == "__main__":
    cycle = infinite_cycle([1, 2, 3])
    for _ in range(12):  # вывожу первые 12 элементов
        print(next(cycle), end=" ")
