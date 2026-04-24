

def calculate_score(player_profit: int, optimal_profit: int) -> int:
    
    if optimal_profit == 0:
        return 0
   
    return round(player_profit / optimal_profit * 100)
