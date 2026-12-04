import time
from OUTILS.combat import combat
from OUTILS.chargement_intro import chargement_intro
#TESTTT 
def page1(gameState: dict) -> int:
    res: int = -2                     # page start
    print("\nVous vivez dans la cité sous terraine dans laquelle vous êtes né.")
    time.sleep(1)
    print("\nPersonne ne sait ce qu'il se passe dehors si ce n'est que l'air y est irrespirable")
    time.sleep(1)
    print("\nDes rumeurs racontent que de la vie subsiste à la surface . . .")
    time.sleep(1)
    print("\nLes autorités du refuge sous-terrain vous convoquent.")
    time.sleep(1)
    print("\nIl n'y a plus assez de place ni de ressources pour tout le monde sous terre.")
    time.sleep(2)
    chargement_intro()
    print("\nOn vous propose une mission : sortir affronter le monde extérieur afin de trouver une zone respirable.")
    print("\n1 - Accepter la mission   2 - Refuser la mission")
    
    choix: str = input("> ")

    if choix == "1":
        res = 2  # Aller vers accepter la mission
    elif choix == "2":
        res = 3  # Aller vers refuser la mission
    else:
        print("Choix invalide.")
        res = 1  # On reste sur cette page[cite: 5]
    res = int(input("cette commande est utilisée pour le débuggage et permet de se téléporter à n'importe quelle page si vous voulez continuer nomralement entrez 2 ou 3"))
    
    return res