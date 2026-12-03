import time
from OUTILS.masque import masque
from OUTILS.combat import combat
from ASCII.elfe import ascii_elfe
def page154(gamestate: dict) -> int :
    res: int = -2
    ascii_elfe()
    print("\nUne puissante elfe apparait devant vous.")
    time.sleep(1)
    print("\nVous devinez que c'est la gardienne du village.")
    time.sleep(1)
    if combat(gameState, "les elfes") is True:
        print("\nL'elfes n'a pas su vous battre, le village n'est donc plus protégé.")
        print("\n1 - Continuer votre chemin    2 - Aller le piller")
        choix : str = input("> ")
        if choix == "1":
            res= 156
        elif choix == "2":
            res = 155
            
        else :
            res = 154
    else:
        res = -1
    masque(gameState)
    return res
        