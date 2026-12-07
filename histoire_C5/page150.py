import time
#from ASCII.grotte import grotte
from OUTILS.masque import masque
def page150(gameState: dict) -> int :
    res: int = -2
    #print(grotte) A CHANGER !! 
    time.sleep(1)
    print("\nAprès avoir marché pendant longtemps, vous tombez sur une grotte.")
    time.sleep(1)
    print("\n1 - Aller l'explorer    2 - Rentrer à la cité pour faire part de votre découverte")
    choix : str = input("> ")
    if choix == "1":
        print("\nVous avez décidé de vous renseigner sur cette grotte.")
        time.sleep(1)
        print("\nLe paysage est tès bucolique avec un air très vivifiant.")
        time.sleep(1)
        res= 153
    elif choix == "2":
        res = 151
        print("\nVous avez fait le choix de la sureté en voulant rentrer chez vous.")
        time.sleep(2)
    else :
        res = 150
    masque(gameState)
    return res
        