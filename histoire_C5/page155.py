import time
def page155(gameState: dict) -> int :
    res: int = -2
    print("\nTrois batiments se dressent devant vous.")
    time.sleep(1)
    print("\n1 - La forge    2 - La bibliothèque    3 - Le centre d'acherie")
    choix : str = input("> ")
    if choix == "1":
        print("\nLa forge réalise des objets sur commande, donc elle n'est pas très bien garnie.")
        time.sleep(2)
        print("\nVous trouvez quand même dans un recoin une paire de dague de l'ombre.")
        choix = "0"
        print("\nVoulez-vous changer d'arme ?")
        while choix == "0":
            choix : str = input("> ").lower()
            if choix == "oui" or choix == "o":
                gameState["inventaire"]["arme"] = {"id": "dague de l'ombre", "atk" : {"nom" : "Entaille des morts [dégats : 4, affaiblissement : 6]" , "dégat" : 4, "affaiblissement" : 6}, "atkspé" : {"nom" : "Pourfendeur clandestin [dégats : 9]", "dégat" : 9} , "atkult" : {"nom" : "Jugement d'Hadès [dégats : 16]" , "dégat" : 16 , "max" : 2}}
                print("\nArme changée.")
            elif choix == "non" or choix == "n":
                print("\nArme non changée.")
            else:
                choix = "0"

        time.sleep(1)
        res= 156
    elif choix == "2":
        print("\nLa bibliothèque est vieille mais toujours bien propre.")
        time.sleep(1)
        print("\nVous trouvez dans un coin un livre sur un dieu grec")
        res = 156
        time.sleep(1)
    elif choix == "3":
        print("\nEn entrant dans le centre de formation, vous tombez sur plein d'armes d'entrainement.")
        time.sleep(2)
        print("\nVous trouvez dans les vestiaires un arc  ancien et des flèches")
        choix = "0"
        print("\nVoulez-vous changer d'arme ?")
        while choix == "0":
            choix : str = input("> ").lower()
            if choix == "oui" or choix == "o":
                gameState["inventaire"]["arme"] = {"id": "arc ancien", "atk" : {"nom" : "Flèche ardente [dégats : 8]" , "dégat" : 8}, "atkspé" : {"nom" : "Oeil de Thésée [dégats : 11]", "dégat" : 11} , "atkult" : {"nom" : "Pluie des esprits [dégats : 20]" , "dégat" : 20 , "max" : 1 }}
                print("\nArme changée.")
            elif choix == "non" or choix == "n":
                print("\nArme non changée.")
            else:
                choix = "0"
        time.sleep(1)
        res = 156
    else :
        res = 155
    return res
        
