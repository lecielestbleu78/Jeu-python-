import time
from OUTILS.masque import masque
def page20(gameState: dict) -> int :
    res: int = -2
    
    print("\nVous pénétrez alors dans la forêt que vous aviez aperçue. Du bleu dans les feuillages à quelques mètres de vous attire votre attention.")
    time.sleep(2)
    print("\nVous pouvez: 1 - Vous en aprocher   2 - Continuer votre chemin en vous en éloignant")
    choix : str = input("> ")
    if choix == "1":
        res= 21
        time.sleep(1)
    elif choix == "2":
        res = 22
        print("\nVous continuez votre chemin.")
        time.sleep(1)
    else :
        res = 20
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1

    return res
        