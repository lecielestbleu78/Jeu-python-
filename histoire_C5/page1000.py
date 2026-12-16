import time
from ASCII.victoire_def import victoire_amere_anime
def page1000(gameState: dict) -> int :
    res: int = -2
    victoire_amere_anime()
    print("\nQuelque chose vous interpelle chez le nouvel aventurier.")
    time.sleep(2)
    print("\nIl vous ressemble étrangement.")
    time.sleep(2)
    print("\nSoudainement, un écran s'affiche devant vous...")
    time.sleep(2)
    print("\n1 - Recommencer    2 - Quitter")
    choix : str = input("> ")
    while choix != "1" and choix != "2":
        choix : str = input("> ")
    if choix == "1":
        res = 1
    else:
        res = 0
    return res