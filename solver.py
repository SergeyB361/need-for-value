from itertools import combinations
from models import Order

def solve(orders: list[Order], capacity: int) -> list[Order]:

    best_subset = []        # лучший найденный вариант
    best_profit = 0         # его прибыль
    
    for r in range(len(orders) + 1):

        for subset in combinations(orders, r):
            
            total_weight = sum(o.weight for o in subset)
            total_profit = sum(o.profit for o in subset)

            if total_weight > capacity:
                continue

            if total_profit > best_profit:
                best_subset = subset
                best_profit = total_profit
    
    return list(best_subset)    

