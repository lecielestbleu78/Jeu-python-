import time
from OUTILS.masque import masque
def page57(gameState: dict) -> int:     #vallée 4
    res: int = -2
    
    print("\nVous lancez l'os que vous avez ramassé mais celui-ci ne calme pas le tigre.")
    time.sleep(1)
    print("\nQue faire :")
    
    print("\n1 - Fuir   2 - Combattre")
    choix : str = input ("> ")
    if choix == "1":
        print("\nUn tigre cours plus vite que toi.")
        time.sleep(1)
        print("\nIl vous rattrappe en deux secondes et tape un croc dans votre estomac.")
        res = -1
    elif choix == "2":
        res = 58
    else:
        res = 57
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res