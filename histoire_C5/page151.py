import time
def page151(gameState: dict) -> int :
    res: int = -2
    print("\nAprès de longs jours de marche, vous parvenez à bon port.")
    time.sleep(1)
    print("\nLa cité vous acclame pour votre découverte.")
    time.sleep(1)
    print("\nLe chef de la cité vous propose de prendre la tête de l'armée qu'il va envoyer dans la grotte.")
    print("\n1 - Accepter    2 - Refuser")
    choix : str = input("> ")
    if choix == "1":
        print("\nVous prenez donc la route après deux petits jours de repos avec derrière vous une armée.")
        time.sleep(1)
        print("\nLa grotte est en fait habitée par une tribu d'elfes noirs qui vus ont repérés bien avant vous.")
        time.sleep(2)
        print("\nAprès une bataille acharnée, votre armée est défaite et vous êtes capturé.")
        time.sleep(2)
        res= 152
    elif choix == "2":
        res = 1000
        print("\nVous vous sentiez fatigué après de telles aventures.")
        time.sleep(1)
        print("\nAprès quelques semaines, vous apprenez que toute l'armée a été tuée dans un combat contre une tribu d'elfes.")
        time.sleep(2)
        print("\nAu final, un autre aventurier est envoyé à votre place.")
        
    else :
        res = 151
    return res