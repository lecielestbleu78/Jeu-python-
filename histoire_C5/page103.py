from OUTILS.masque import masque
import time
from OUTILS.combat import combat
def page103(gameState: dict) -> int:
    res: int = -2
    print("\nVous rester discret mais le combat semble inévitable si vous voulez les faire sortir de la grotte pour vous y installer avec les vôtres.")
    time.sleep(2)
    print("\nVous attaquer les orcs qui peuplent le campement par surprise.")
    gameState["force"] += 5
    if combat(gameState, "les orcs") is True:
        res = 102
    else :
        res = -1
    gameState["force"] -= 5
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res