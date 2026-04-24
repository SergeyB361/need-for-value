# Модуль с описанием классов

class Order:
    def __init__(self, name: str, weight: int, profit: int):
        self.name = name
        self.weight = weight
        self.profit = profit

class Van:
    def __init__(self, capacity: int):
        self.capacity = capacity

