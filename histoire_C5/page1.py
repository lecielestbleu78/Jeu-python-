import time
from OUTILS.combat import combat
from ASCII.cite_souterraine import cite_souterraine
def page1(gameState: dict) -> int:
    res: int = -2                     # page start
    print("\nVous vivez dans la cité souterraine dans laquelle vous êtes né.")
    time.sleep(2)
    cite_souterraine(graine=7, images=20, pause=0.06, afficher=True)
    print("\nPersonne ne sait ce qu'il se passe dehors si ce n'est que l'air y est irrespirable")
    time.sleep(1)
    print("\nDes rumeurs racontent que de la vie subsiste à la surface . . .")
    time.sleep(1)
    print("\nLes autorités du refuge sous-terrain vous convoquent.")
    time.sleep(1)
    print("\nIl n'y a plus assez de place ni de ressources pour tout le monde sous terre.")
    time.sleep(2)
    print("\nOn vous propose une mission : sortir affronter le monde extérieur afin de trouver une zone respirable.")
    print("\n1 - Accepter la mission   2 - Refuser la mission")
    
    choix: str = input("> ")

    if choix == "1":
        res = 2  # Aller vers accepter la mission
    elif choix == "2":
        res = 3  # Aller vers refuser la mission
    elif choix == "c5":
        res = int(input("page de destination ?"))
        armure : str = input("quelle armure ? 1- combattant\t2- éclaireur")
        if armure == "2":
            gameState["inventaire"]["armure"] = {"id": "armure éclaireur", "agilité": 1, "force": 6}
        if armure == "1":
            gameState["inventaire"]["armure"] = {"id": "armure du combattant", "agilité": 3, "force": 10}
        gameState["inventaire"]["masque"] = {"durabilité": 200}
        gameState["inventaire"]["arme"] = {"id": "canif", "atk" : {"nom" : "coup bas [affaiblissement : 3]" , "dégat" : 5, "affaiblissement" : 3}, "atkspé" : {"nom" : "lame cachée", "dégat" : 5} , "atkult" : {"nom" : "baiser d'acier [poison : 2]" , "dégat" : 10 , "max" : 1 , "poison" : 2}}
    else:
        print("Choix invalide.")
        res = 1  # On reste sur cette page[cite: 5]
    return res
