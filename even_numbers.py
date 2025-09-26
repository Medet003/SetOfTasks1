def even_numbers(limit):
    for num in range(0, limit + 1, 2):
        yield num

if __name__ == "__main__":
    for n in even_numbers(28):
        print(n, end=" ")

