import time
from OUTILS.masque import masque
def page10(gameState: dict) -> int:     #extérieur 2
    res: int = -2

    print("\nL'air de dehors est irrespirable.")
    time.sleep(1)
    print("\nVous vous équipez du masque afin de ne pas manquer d'air.")
    time.sleep(1)
    print("\nVous prenez quelques minutes pour admirer le paysage autour de vous.")
    time.sleep(1)
    print("\nL'atmosphère est pesante mais étrangement, elle ne vous effraye pas.")
    
    
    print("\nAppuyez sur Entrée pour continuer...")
    input()
    res = 11
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res