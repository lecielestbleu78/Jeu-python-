import time
from OUTILS.masque import masque
from OUTILS.coffre import coffre
def page15(gameState: dict) -> int:     #montagne3(3)
    res: int = -2

    print("\nLa vue est magnifique.")
    time.sleep(1)
    print("\nVous décidez de manger une viande de bouquetin tout en admirant le paysage autour de vous.")
    time.sleep(1)
    print("\nSoudainement un coffre apparait devant vous.")
    print("\n1 - L'ouvrir    2 - L'ignorer")
    choix : str = input(">")
    while choix != "1" and choix != "2":
        choix : str = input(">")
    if choix == "1":
        coffre(gameState)
    else:
        print("\nOn est d'accord, il avait l'air louche ce coffre.")

    print("\nIl est maintenant temps de redescendre, vous remarquez un chemin plus court.")
    print("\n1 - Prendre le chemin court   2 - Retourner d'où on vient")
    
    gameState["inventaire"]["viande de bouquetin"]["quantité"] -= 1
    choix : str = input("> ")
    
    if choix == "1":
        print("\nVous avez voulu gagner du temps.")
        time.sleep(1)
        print("\nIl ne faut pas confondre vitesse et précipitation.")
        time.sleep(1)
        print("\nVous glissez de la falaise. La chute est fatale, vous mourrez!")
        time.sleep(3)
        res = -1
    elif choix == "2":
        print("\nVous parvenez en bas de la montagne, à votre point de départ.")
        
        
        res = 16
    else:
        res = 15
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res