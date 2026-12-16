from OUTILS.masque import masque
import time
def page105(gameState: dict) -> int:
    res: int = -2
    
    print("\nLa grotte enfin à vous, vous décidez d'entamer votre retour à votre cité")
    time.sleep(1)
    print("\nVous arrivez là-bas en héros et sauvez votre peuple (pour l'instant...)")
    res=0
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res
