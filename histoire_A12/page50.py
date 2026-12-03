import time
from ASCII.village import village
from OUTILS.masque import masque
from OUTILS.chargement import chargement
def page50(gameState: dict) -> int:     #vallée 1
    res: int = -2

    print("\nVous êtes dans la vallée.")
    time.sleep(1)
    print("\nC’est un trou de verdure où chante une rivière")
    time.sleep(1.5)
    print("\nAccrochant follement aux herbes des haillons")
    time.sleep(1.5)
    print("\nD’argent ; où le soleil, de la montagne fière,")
    time.sleep(1.5)
    print("\nLuit : c’est un petit val qui mousse de rayons.")
    time.sleep(1.5)
    print("\n")
    chargement("Vous marchez")
    
    village()
    print("\nSoudainement, vous tombez sur un village de gobelin.")
    time.sleep(2)
    print("\n1 - Passez par la forêt    2 - Le piller    3 - Aller parlementer")
    choix : str = input("> ")
    
    if choix == "1":
        print("\nVous choisissez de passer par la forêt.")
        res = 20
    elif choix == "2":
        print("\nVous attaquez sans pitié le village de gobelins.")
        if gameState["inventaire"]["armure"]["id"] == "armure éclaireur":
            print("Les gobelins étaient trop nombreux, vous mourrez.")
            time.sleep(1)
            res = -1
        elif gameState["inventaire"]["armure"]["id"] == "armure du combattant":
            print("\nLe combat a été rude mais votre armure vous a permis de ganer la bataille.")
            time.sleep(1)
            res = 54
    elif choix == "3":
        print("\nVous avez décider d'aller parlementer avec les gobelins")
        time.sleep(1)
        res = 52
    else:
        res = 50
    masque(gameState)
    return res