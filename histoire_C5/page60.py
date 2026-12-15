import time
from OUTILS.masque import masque
def page60(gameState: dict) -> int:     #chemin retour
    res: int = -2
    
    print("\nVous êtes donc revenu sur vos pas.")
    time.sleep(1)
    print("\nDeux autres chemins s'offrent à vous :")
    print("\n1 - Forêt sombre   2 - Montagne enneigée")
    choix : str = input ("> ")
    if choix == "1":
        res = 20
    elif choix == "2":
        res = 12
    else:
        res = 60
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res