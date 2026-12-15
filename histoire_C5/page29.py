from OUTILS.masque import masque
import time
def page29(gameState: dict) -> int :
    res: int = -2
    print("\nLe corps du dragon vient de s'écraser au sol et gise maitenant dans la forêt.")
    time.sleep(1)
    print("\nEn voyant cette carcasse vous décidez de : 1 - dépecer le dragon et vous revêtir de sa peau      2 - te laisser guider par l'instinct du dragon dans la forêt      3 - se jeter dans le feu      4 - manger le dragon")
    choix : str = input("> ")
    if choix == "1":
        print("\nvous sortez le couteau de votre sac et vous confectionnez une armure en peau de dragon qui vous rend très fier et charismatique.")
        time.sleep(1)
        res = 30
        gameState["inventaire"]["armure"] = {"id" : "armure dragon", "force" : 50, "agilité" : 30}
    elif choix == "2":
        res =30
    elif choix == "3":
        res = 31
    elif choix == "4":
        print("\nAvec votre couteau vous couper des jambons de dragon et les manger un par un, vous vous régalez et n'avez plus faim.")
        gameState["vie"]+=30
        res = 30
    else :
        res=29
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res
    