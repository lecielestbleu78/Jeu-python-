import time
def page49(gameState: dict) -> int:     #vallée préli
    res: int = -2

    print("\nLa chute était brutale.")
    print("\nHeureusement que la rivière était là pour amortir votre chute")
    print("\nVous avez perdu 30 points de vie.")
    
    
    gameState["vie"] -= 30
    time.sleep(3)
    print("\nVous vous êtes retrouvé dans une vallée où l'air est assez désagréable")
    print("\nAppuyez sur Entrée pour continuer...")
    input()
    res = 50
    return res