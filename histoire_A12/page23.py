from OUTILS.qte import qte
import time
def page23(gameState: dict) -> int :
    res: int = -2
    print("\n\n\n\n\n\n\n\n")
    print("\nVous vous retrouver dans ce réseau de tunnel plongé dans la pénombre.")
    print("\nEn mettant votre main devant vous vous comprenez que deux tunnels partent de là où vous vous trouvez.")
    print("\nVous pouvez : 1 - Prendre le tunnel qui continue tout droit      2 - Prendre le tunnel qui tourne à gauche")
    choix : str = input("> ")
    if choix == "1" :
        res = 24
    elif choix =="2":
        print("\nLe chemin que vous avez choisi d'emprunter descend abruptement et est très glissant")
        time.sleep(2)
        if qte(45):
            res = 23
        else :res = 28
    else:
        res =23
    return res
