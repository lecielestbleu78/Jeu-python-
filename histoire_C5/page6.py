import time

def page6(gameState: dict) -> int:      #refus 2
    res: int = -2
    
    print("\nVous êtes resté sous terre. La situation dégénère de jour en jour.")
    time.sleep(1)
    print("\nLes réserves d'air et de nourriture s'épuisent, la panique gagne les tunnels.")
    print("\n1 - Tenter de fuir vers un autre secteur   2 - Rester cloîtré chez vous")

    choix: str = input("> ")

    if choix == "1" or choix == "2":
        res = 7
    else:
        print("\nChoix invalide.")
        res = 6
    
    return res