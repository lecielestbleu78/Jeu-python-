from OUTILS.masque import masque
from OUTILS.combat import combat
import time
def page101(gameState: dict) -> int:     
    res: int = -2
    time.sleep(1)
    print("\nDes orcs qui habitaient dans le camp vous remarquent et semblent s'énerver.")
    print("\nVous pouvez   1 - essayer de parlementer      2 - les affronter")
    choix : str= input(">")
    if choix == "1" :
        print("\nVous essayer de discuter avec eux mais aucun d'eux ne semblent réceptifs et ils vous attaquent.")
        if combat(gameState, "les orcs") is True :
            res = 102
        elif combat(gameState, "les orcs") is False :
            res = -1
        else :
            print("ERREUR COMBAT")
    elif choix == "2":
        print("\nVous vous jeter sauvagement sur eux.")
        if combat(gameState, "les orcs") is True :
            res = 102
        elif combat(gameState, "les orcs") is False :
            res = -1
        else :
            print("ERREUR COMBAT")
    else:
        res = 101
    masque(gameState)
    return res
        