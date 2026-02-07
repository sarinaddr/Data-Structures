class CQueue:
    def __init__(self, limit=10):
        self.Q = [None] * limit
        self.limit = limit
        self.front = -1
        self.rear = -1

    def is_empty(self):
        return self.front == -1

    def is_full(self):
        return (self.rear + 1) % self.limit == self.front

    def insert(self, data):
        if self.is_full():
            print('full')
            return -1
        if self.is_empty():
            self.front = 0
            self.rear = 0
        else:
            self.rear = (self.rear + 1) % self.limit
        self.Q[self.rear] = data

    def delete(self):
        if self.is_empty():
            print('empty')
            return -1
        temp = self.Q[self.front]
        if self.front == self.rear:
            self.front = -1
            self.rear = -1
        else:
            self.front = (self.front + 1) % self.limit
        return temp

    def find(self, x):
        if self.is_empty():
            return -1
        i = self.front
        while True:
            if self.Q[i] == x:
                return i
            if i == self.rear:
                break
            i = (i + 1) % self.limit
        return -1

    def show_valid(self):
        if self.is_empty():
            print("Queue is empty")
            return
        print("Valid Elements:")
        i = self.front
        while True:
            print(f"Index {i}: {self.Q[i]}")
            if i == self.rear:
                break
            i = (i + 1) % self.limit

    def show_invalid(self):
        print("Invalid/Empty Slots in Array:")
        if self.is_empty():
            for i in range(self.limit):
                print(f"Index {i}: {self.Q[i]}")
            return

        valid_indices = []
        i = self.front
        while True:
            valid_indices.append(i)
            if i == self.rear:
                break
            i = (i + 1) % self.limit

        for idx in range(self.limit):
            if idx not in valid_indices:
                print(f"Index {idx}: {self.Q[idx]}")

    def replace(self, data, new_data):
        if self.is_empty():
            return False
        i = self.front
        found = False
        while True:
            if self.Q[i] == data:
                self.Q[i] = new_data
                found = True
            if i == self.rear:
                break
            i = (i + 1) % self.limit
        return found