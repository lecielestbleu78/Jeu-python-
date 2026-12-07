import time
def page1000(gameState: dict) -> int :
    res: int = -2
    print("\nQuelque chose vous interpelle chez le nouvel aventurier.")
    time.sleep(2)
    print("\nIl vous ressemble étrangement.")
    time.sleep(2)
    print("\nSoudainement, un écran s'affiche devant vous...")
    time.sleep(2)
    print("\n1 - Recommencer    2 - Quitter")
    choix : str = input("> ")
    if choix == "1":
        res = 1
    elif choix == "2":
        res = 0

    else :
        res = 1000
    return res