from models import Order
import random

def generate_orders(n: int) -> list[Order]:
    
    orders = []

    for i in range(n):

        weight = random.randint(1, 15)
        profit = random.randint(50, 500)
        order = Order(f"Груз {i + 1}", weight, profit)

        orders.append(order)

    return orders

