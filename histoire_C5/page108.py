from ASCII.victory import victory_animee()
import time
def page108(gameState: dict) -> int:     
    res: int = -2
    print("\nMaintenant accompagné de votre fidèle camarade, vous entamez le retour.")
    time.sleep(2)
    print("\nVotre arrivée dans la cité est digne du sacrement du roi actuel.")
    time.sleep(1)
    print("\nVotre cité migre vers cette grotte.")
    time.sleep(1)
    print("\nGrâce à vous, tout le monde vit en paix dans la grotte.")
    time.sleep(2)
    victory_animee()
    res = 0
    return res