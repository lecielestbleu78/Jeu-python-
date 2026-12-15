import time
from OUTILS.masque import masque
def page58(gameState: dict) -> int:     #vallée 4
    res: int = -2
    
    print("\nLe combat va être acharné.")
    time.sleep(1)
    
    if gameState["inventaire"]["armure"]["id"] == "armure éclaireur":
        print("\nVous parvenez à esquiver presque tous les coups du tigre.")
        time.sleep(1)
        print("\nAprès 5 minutes, le tigre s'effondre car il était infesté par la maladie de l'os que vous avez lancé.")
        time.sleep(1)
        print("\nVous avez été blessé que brièvement (-15HP) mais vous avez remporté le combat.")
        time.sleep(1)
        gameState["vie"] -= 15
        res = 59
    elif gameState["inventaire"]["armure"]["id"] == "armure du combattant":
        print("\nVotre armure vous empêche de bouger vite, mais vous arrivez à encaisser les coups du tigre sans vous faire trop mal.")
        time.sleep(2)
        print("\nAprès une dizaine de minutes, le tigre s'effondre à cause d'une maladie qui infectait l'os.")
        time.sleep(1)
        print("\nVous avez donc gagné mais vous perdez 25 points de vie.")
        time.sleep(1)
        gameState["vie"] -= 25
        res = 59
    else:
        res = 58
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res