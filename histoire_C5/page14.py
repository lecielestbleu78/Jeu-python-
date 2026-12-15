from OUTILS.masque import masque
def page14(gameState: dict) -> int:     #montagne 2(3)
    res: int = -2

    print("\nLe combat à légèrement abimé votre masque. Rien de bien grave.")
    
    
    print("\n1 - Continuer à monter   2 - Redescendre")
    choix : str = input ("> ")
    if choix == "1":
        print("\nVous atteignez le sommet de la montagne.")
        print("\nAppuyez sur Entrée pour continuer...")
        input()
        res = 15
    elif choix == "2":
        print("\nVous parvenez en bas de la montagne, à votre point de départ.")
        res = 16
    else:
        res = 14
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res