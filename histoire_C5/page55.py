import time
from OUTILS.masque import masque
from OUTILS.combat import combat
def page55(gameState: dict) -> int:     #vallée 2
    res: int = -2

    print("\nVous attaquez donc le tigre.")
    time.sleep(1)
    
    if combat(gameState ,"le tigre") is True:
        print("\nLe combat était acharné, vous vous y êtes dédié corps et âme.")
        time.sleep(2)
        print("\nVous avez éliminer la cible.")
        res = 100
    else:
        print("\nLe tigre était trop fort pour vous, vous avez échoué.")
        time.sleep(1)
        res = -1
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res