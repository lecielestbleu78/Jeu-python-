from OUTILS.masque import masque
import time
def page107(gameState: dict) -> int:    
    res: int = -2
    time.sleep(1)
    print("\nEn vous approchant de la lueur vous vous rendez compte qu'il s'agit d'un campement avec un feu et des tentes en os et en peaux.")
    print("\n1 - vous approcher du campement      2 - rester discret ")
    choix : str = input(">")
    if choix == "1" :
        res = 101
    elif choix == "2":
        res = 103
    else :
        res = 107
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res