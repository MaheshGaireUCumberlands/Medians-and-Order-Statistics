class Array:
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.data = [None] * capacity

    def insert(self, index, value):
        if self.size == self.capacity:
            raise Exception("Array is full")

        if index < 0 or index > self.size:
            raise Exception("Index out of bounds")

        # Shift right
        for i in range(self.size, index, -1):
            self.data[i] = self.data[i - 1]

        self.data[index] = value
        self.size += 1

    def delete(self, index):
        if index < 0 or index >= self.size:
            raise Exception("Index out of bounds")

        # Shift left
        for i in range(index, self.size - 1):
            self.data[i] = self.data[i + 1]

        self.data[self.size - 1] = None
        self.size -= 1

    def get(self, index):
        if index < 0 or index >= self.size:
            raise Exception("Index out of bounds")
        return self.data[index]

    def __str__(self):
        return str(self.data[:self.size])


class Matrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = [[0] * cols for _ in range(rows)]

    def set(self, r, c, value):
        self.data[r][c] = value

    def get(self, r, c):
        return self.data[r][c]

    def __str__(self):
        return "\n".join(str(row) for row in self.data)
