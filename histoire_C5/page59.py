import time
from OUTILS.masque import masque
def page59(gameState: dict) -> int:     #vallée 5
    res: int = -2
    print("\nQue voulez-vous faire:")
    time.sleep(1)
    print("\n1 - Repartir en arrière    2 - Fouiller le corps du tigre    3 - Continuer")

    choix : str = input ("> ")
    if choix == "1":
        res = 60
    elif choix == "2":
        print("\nVous récupérez une dent et un fil pour faire une arme : Le Fléau des esprits.")
        print("\nVoulez-vous changer d'arme ?")
        choix = ""
        while choix != "oui" and choix != "non":
            choix : str = input(">").lower().strip()
        if choix == "oui":
            gameState["inventaire"]["arme"] = {"id": "fléau des esprits", "atk" : {"nom" : "Siphon de rédemption [dégats : 9]" , "dégat" : 9}, "atkspé" : {"nom" : "Carillon d'absolution [soins : 10]", "soin" : 10} , "atkult" : {"nom" : "Appel des veilleurs [dégats : 9, poison : 8]" , "dégat" : 9 , "max" : 2 , "poison" : 8}}
        time.sleep(1)
        print("\nVous remarquez que des loups vous observent en haut de la colline.")
        time.sleep(1)
        print("\n1 - Continuer    2 - Revenir sur vos pas")
        choix : str = input ("> ")
        if choix == "1":
            print("\nVous continuez malgré la présence des loups.")
            time.sleep(1)
            print("\nSoudainement vous tombez sur une grotte mystérieuse.")
            res = 100
        elif choix == "2":
            res = 60
        else:
            res = 59
    elif choix == "3":
        print("\nVous coninuez votre chemin lorsque vous tombez sur une grotte mystérieuse.")
        time.sleep(2)
        res = 100
    else:
        res = 59
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res
