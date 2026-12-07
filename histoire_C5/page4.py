import time

def page4(gameState: dict) -> int:    #ascenceur 1
    res: int = -2

    print("\nVous vous dirigez vers la sortie sous les applaudissements de toute la cité.")
    print("\nL'ascenceur de service vous attend en bas, vous montez dedans...")
    time.sleep(1)
    print("\nMalheureusement, un bug critique secoue l'ascenseur de service !")
    print("\nUne question apparait sur l'écran...")

    print("\nAppuyez sur Entrée pour continuer...")
    input()

    res = 5
    
    return res