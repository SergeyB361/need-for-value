from models import Order

def display_orders(orders, capacity):

    print(f"Грузоподъемность = {capacity}")
    print("==============================")
    print(f"{'№':<3} {'Заказ':<15} {'Вес':<5} Прибыль")
    print("==============================")

    for i, order in enumerate(orders, start=1):
        
        print(f"{i:<3} {order.name:<15} {order.weight:<5} {order.profit}")



def get_player_choice(orders, capacity):
    pass



def display_round_result(player_choice, optimal, score):    
    pass



def display_session_result(total_score, rounds):
    pass