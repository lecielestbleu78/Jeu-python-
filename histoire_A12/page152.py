import time
from OUTILS.masque import masque
def page152(gameState: dict) -> int :
    res: int = -2
    print("\nLes elfes vous torturent pendant des jours et des jours...")
    time.sleep(2)
    print("\nIls vous demandent des informations sur vos intention et sur qui vous envoie.")
    time.sleep(2)
    print("\nVous devinez qu'ils ont comme intention de mettre à feu et à sang votre cité.")
    print("\n1 - Se taire    2 - Livrer les informations qu'ils veulent")
    choix : str = input("> ")
    if choix == "1":
        print("\nAprès 4 jours de châtiments corporels, vous succombez à vos blessures.")
        time.sleep(2)
        res= -1
    elif choix == "2":
        res = 1000
        print("\nVous leur montrez sur une carte de la région l'emplacement de votre ville.")
        time.sleep(2)
        print("\nLa tribu s'organise à donner l'assault.")
        time.sleep(1)
        print("\n5 jours après, les femmes guerrières de la société matriarcale reviennent.")
        time.sleep(2)
        print("\nSur l'une des lances, se tient fièrement la tête déchue du chef Albert.")
        time.sleep(2)
        print("\nVotre égoïsme à poussé la mort de tout votre peuple.")
        time.sleep(2)
    else :
        res = 152
    masque(gameState)
    return res