import time
from OUTILS.masque import masque
def page153(gameState: dict) -> int :
    res: int = -2
    
    print("\nVous devinez la présence d'un village.")
    time.sleep(1)
    print("\n1 - Trouver des habitants    2 - Fuir    3 - Attaquer")
    choix : str = input("> ")
    if choix == "1":
        print("\nVous souhaitez en apprendre plus sur cette tribu intrigante.")
        time.sleep(1)
        print("\nLes elfes ont peur de vous et s'enferment chez eux.")
        time.sleep(1)
        print("\nDes gardes apparaissent et vous demandent gentiment de rentrer chez vous.")
        time.sleep(2)
        print("\nVous décidez ainsi de retourner dans la cité pour faire part de vos informations.")
        print("\nLe chef de la ville vous félicite car même si vous n'avez pas trouvé de nouveau lieux pour s'établir,")
        print("\nVous avez fait avancer la recherche grâce à vos talents de cartographie.")
        time.sleep(3)
        print("\nAu final, un autre aventurier est envoyé à votre place pour continuer l'exploration.")
        time.sleep(2)
        res= 1000
    elif choix == "2":
        res = -1
        print("\nVous avez remarqué que vous étiez surveillé par des sentinelles.")
        time.sleep(1)
        print("\nVous courez pour vous éloigner d'ici, mais la précipitation vous empêche de voir un ravin.")
        time.sleep(2)
        print("\nVous tombez la tête la première.")
        time.sleep(2)
    elif choix == "3":
        print("\nVous décidez d'attaquer le village.")
        time.sleep(1)
        res = 154
    else :
        res = 153
    masque(gameState)
    return res
        