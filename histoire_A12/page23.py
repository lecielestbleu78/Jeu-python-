
import time
def page23(gameState: dict) -> int :
    res: int = -2
    
    print("\nVous vous retrouver dans ce réseau de tunnel plongé dans la pénombre.")
    time.sleep(1)
    print("\nEn mettant votre main devant vous vous comprenez que deux tunnels partent de là où vous vous trouvez.")
    time.sleep(1)
    print("\nVous pouvez : 1 - Prendre le tunnel qui continue tout droit      2 - Prendre le tunnel qui tourne à gauche")
    choix : str = input("> ")
    if choix == "1" :
        res = 24
    elif choix =="2":
        res = 28
    else:
        res =23
    return res
