import time
from OUTILS.masque import masque
def page53(gameState: dict) -> int:     #vallée 4
    res: int = -2


    print("\n1 - L'attaquer   2 - Essayer de le carresser    3 - Lui donner l'os    4 - Fuir")
    choix : str = input ("> ")
    if choix == "1":
        res = 55
    elif choix == "2":
        print("\nVous tentez de carresser le tigre")
        time.sleep(1)
        gameState["secret"] += 1
        if gameState["secret"] == 4:
            res = 530
        else:
            res = 53
            print("\nRien ne se passe")
        time.sleep(1)
    elif choix == "3":
        if gameState.get("inventaire", {}).get("os") == "os de gobelin":
            del gameState["inventaire"]["os"]
            res = 57
        else:
            print("\nDommage, vous avez voulu nous duper.")
            print("-20HP dans ta gueule.")
            gameState["vie"] -= 20
            time.sleep(1)
            print("\nVous êtes obligé de prendre le combat.")
            res = 55
    elif choix == "4":
        print("\nUn tigre cours à 60 km/h, tu as vraiment cru avoir une chance.")
        print("\nLe tigre vous déchiquette.")
        time.sleep(2)
        res = -1
    else:
        res = 53
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res