import time

def page7(gameState: dict) -> int:       #refus 3(1)
    res: int = -2

    print("\nLe manque de nourriture et la violence qui éclate dans le refuge finissent par briser votre foyer.")
    time.sleep(1)
    print("\nToute votre famille meurt tragiquement dans l'insurrection.")
    print("\nAppuyez sur Entrée pour continuer...")
    input()

    res = 8
    
    return res