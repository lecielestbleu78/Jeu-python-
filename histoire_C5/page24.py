from OUTILS.qte import qte
import time
def page24(gameState: dict) -> int :
    res: int = -2
    print("\n\n\n\n\n\n\n\n")
    print("\nLe tunnel glisse beaucoup et est toujours plongé dans le noir.")
    print("\nVous parvenez finalement à un nouvel embranchement.")
    print("\n1 - aller à droite      2 - aller tout droit      3 - aller à gauche")
    choix : str = input("> ")
    if choix == "1" :
        print("\nLe chemin que vous avez choisi d'emprunter descend abruptement et est très glissant")
        print("\nVous voyez une racine qui dépasse des parois du tunnel et vous y accrochez")
        time.sleep(2)
        if qte(45):
            res = 24
            print("\nVous avez réussi à vous hisser grâce à la racine qui dépassait et êtes revenu à là où vous étiez avant de glissé")
        else :res = 28
    elif choix == "2" :
        res =28
    elif choix =="3":
        res =25
    else :
        res =24
    return res