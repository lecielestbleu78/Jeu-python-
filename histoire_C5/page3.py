import time

def page3(gameState: dict) -> int:      #cas refus mission
    res: int = -2

    print("\nVous refusez la mission. Vous préférez rester en sécurité avec vos proches sous terre.")
    time.sleep(1)
    print("\nCependant, les jours passent et la surpopulation entraîne de terribles tensions...")
    print("\nAppuyez sur Entrée pour continuer...")
    input()

    res = 6
    
    return res