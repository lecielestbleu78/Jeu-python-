import time
from OUTILS.masque import masque
def page15(gameState: dict) -> int:     #montagne3(3)
    res: int = -2

    print("\nLa vue est magnifique.")
    print("\nVous décidez de manger une viande de bouquetin tout en admirant le paysage autour de vous.")
    time.sleep(1)
    print("\nIl est maintenant temps de redescendre, vous remarquez un chemin plus court.")
    print("\n1 - Prendre le chemin court   2 - Retourner d'où on vient")
    
    gameState["inventaire"]["viande de bouquetin"]["quantité"] -= 1
    choix : str = input("> ")
    
    if choix == "1":
        print("\nVous avez voulu gagner du temps.")
        print("\nIl ne faut pas confondre vitesse et précipitation.")
        print("\nVous glissez de la falaise. La chute est fatale, vous mourrez!")
        time.sleep(3)
        res = -1
    elif choix == "2":
        print("\nVous parvenez en bas de la montagne, à votre point de départ.")
        
        
        res = 16
    else:
        res = 15
    masque(gameState)
    return res