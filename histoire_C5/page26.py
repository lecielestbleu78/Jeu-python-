from OUTILS.qte import qte
import time
def page26(gameState: dict) -> int:
    res: int = -2
    print("\n\n\n\n\n\n\n\n")
    print("\nCela fait maintenant plusieurs heures que vous parcourez ces longs tunnels boueux dans le noir. Vous commencez à devenir fou.")
    print("\nAu loin vous entendez des échos parcourir les tunnels alors que vous tombez sur encore un autre embranchement.")
    print("\n1 - aller tout droit      2 - aller à gauche      3 - aller à droite")
    choix: str = input("> ")

    if choix == "1":
        res = 150
    elif choix in ("2", "3"):
        print("\nLe chemin que vous avez choisi d'emprunter descend abruptement et est très glissant")
        print("\nVous voyez une racine qui dépasse des parois du tunnel et vous y accrochez")
        time.sleep(2)
        if qte(45):
            res = 26
            print("\nVous avez réussi à vous hisser grâce à la racine qui dépassait et êtes revenu à là où vous étiez avant de glisser")
        else:
            res = 28
    else:
        res = 26

    return res