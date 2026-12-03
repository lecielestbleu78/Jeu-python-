
import time
def page25(gameState: dict) -> int :
    res: int = -2
    
    print("\nLe tunnel glisse toujours beaucoup mais vous arrivez au bout de celui-ci.")
    print("\n1 - aller tout droit      2 - aller à gauche")
    choix : str = input("> ")
    if choix == "1":
        res = 28
    elif choix == "2":
        res = 26
    else :
        res = 25
    return res
        
