from OUTILS.masque import masque
from OUTILS.combat import combat
import time
def page27(gameState: dict) -> int :
    res: int = -2
    
    print("\nEn voyant le dragon qui vous survole vous décidez :")
    print("\n1 - Vous enfuir      2 - Vous jeter dans le feu     3 - Essayer d'attaquer le dragon")
    choix : str = input("> ")
    if choix == "1" :
        res = 11
        print("\nVous prenez vos jambes à votre cou.")
    elif choix == "2":
        print("\nVous décidez de vous jeter dans le feu.")
        time.sleep(1)
        if gameState["inventaire"]["armure"]["id"]== "armure dragon":
            gameState["vie"]+=30
            gameState["force"]+=50
            gameState["agilité"] +=30
            gameState["chance"]+= 20
            print("\nL'instinct du dragon vous guide vers une grotte.")
            res = 150
        else:
            res =-1
            print("\nLe feu vous brûle mais le dragon vous laisse tranquille. Vous mourez rapidement du feu.")
    elif choix == "3" :
        if combat(gameState, "le dragon") is True:
            res =29
            print("\nVous êtes parvenu à terrasser ce dragon vous sentez son énergie vous envahir et vous guider.")
        else:
            res = -1
    else :
        res = 27
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res
        

