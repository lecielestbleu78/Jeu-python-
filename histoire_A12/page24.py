
import time
def page24(gameState: dict) -> int :
    res: int = -2
    
    print("\nLe tunnel glisse beaucoup et est toujours plongé dans le noir.")
    time.sleep(1)
    print("\nVous parvenez finalement à un nouvel embranchement.")
    time.sleep(1)
    print("\n1 - aller à droite      2 - aller tout droit      3 - aller à gauche")
    choix : str = input("> ")
    if choix == "1" :
        res = 28
    elif choix == "2" :
        res =28
    elif choix =="3":
        res =25
    else :
        res =24
    return res