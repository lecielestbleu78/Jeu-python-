import time
from OUTILS.jeu_trafiquant import jeu_trafiquant
from ASCII.trafiquant import portrait_trafiquant_anime
def page4(gameState: dict) -> int:    #ascenceur 1
    res: int = -2

    print("\nVous vous dirigez vers la sortie sous les applaudissements de toute la cité.")
    time.sleep(1)
    print("\nUn homme vous interpelle.")
    time.sleep(2)
    portrait_trafiquant_anime()
    jeu_trafiquant(gameState)
    print("\nL'ascenceur de service vous attend en bas, vous montez dedans...")
    time.sleep(1)
    print("\nMalheureusement, un bug critique secoue l'ascenseur de service !")
    time.sleep(2)
    print("\nUne question apparait sur l'écran...")
    time.sleep(1)
    print("\nAppuyez sur Entrée pour continuer...")
    input()

    res = 5
    
    return res