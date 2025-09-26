class Countdown:
    def __init__(self, n):
        if not isinstance(n, int):
            raise TypeError("n must be an integer")
        self.n = n

    def __iter__(self):
        return self

    def __next__(self):
        if self.n <= 0:
            raise StopIteration
        current = self.n
        self.n -= 1
        return current

if __name__ == "__main__":
    for num in Countdown(7):
        print(num, end=" ")

