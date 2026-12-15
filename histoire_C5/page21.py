from OUTILS.masque import masque
import time
def page21(gameState: dict) -> int :
    res: int = -2
    
    print("\nVous vous approchez de cet objet bleu et constatez qu'il ne s'agit que d'un fruit, vous le prenez prudemment en main.")
    time.sleep(2)
    print("\nVous pouvez alors :")
    print("\n1 - Le manger maintenant      2 - Le mettre dans votre sac      3 - Le jeter")
    choix : str = input("> ")
    if choix =="1" :
        gameState["vie"] -= 10
        gameState["force"] += 5
        print("\nVous vous sentez malade mais avez un gros boost de confiance.")
        print("\nVous gagnez 5 force mais perdez 10 vie")
        time.sleep(1)
        print("\nVous continuez ensuite votre chemin dans la forêt.")
        time.sleep(1)
        res = 22
    elif choix == "2" :
        gameState["inventaire"]["fruit"] = 1
        print("\nVous mettez le fruit dans votre sac.")
        time.sleep(1)
        print("\nVous continuez ensuite votre chemin dans la forêt.")
        print(gameState["inventaire"])
        time.sleep(1)
        res =22
    else :
        res = 21
    
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    
    return res

         