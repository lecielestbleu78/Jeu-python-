from OUTILS.masque import masque
def page16(gameState: dict) -> int:     #chemin retour 
    res: int = -2
    print("\nDeux autres choix s'offrent donc à vous : ")
    print("\n1 - Forêt sombre   2 - Vallée")
    choix: str = input("> ")
    if choix == "1":
        res = 20
    elif choix == "2":
        res = 50
    else:
        print("\nChoix invalide")
        res = 16
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res