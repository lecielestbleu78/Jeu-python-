import time
from OUTILS.masque import masque
def page13(gameState: dict) -> int:     #montagne 2(1)
    res: int = -2

    print("\nVous êtes au milieu de la montagne.")
    print("\n1 - Redescendre   2 - Continuer à monter")
    
    choix : str = input("> ")
    if choix == "1":
        print("\nVous avez oublié de marquer votre chemin vous êtes perdu et le froid vous ronge le corps.")
        print("\nVous mourrez dans votre sommeil")
        time.sleep(3)
        res = -1
    elif choix == "2":
        print("\nLe froid attaque vos membres et vous n'arrivez plus à bouger.")
        print("\nVous mourrez à cause des températures glaciales")
        time.sleep(3)
        res = -1
    else:
        res = 13
    
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res