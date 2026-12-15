import time
from OUTILS.masque import masque
from OUTILS.combat import combat
def page12(gameState: dict) -> int:     #montagne1
    res: int = -2

    print("\nVous avez décidé de passer par la montagne.")
    print("\nArrivé à une altitude conséquente, vous rencontrez un bouquetin.")
    print("\n1 - Redescendre   2 - Suivre le bouquetin   3 - Le tuer")
    
    choix: str = input("> ")
    
    if choix == "2":
        if gameState["inventaire"]["armure"]["id"] == "armure éclaireur":
            print("\nLe bouquetin vous mène à une grotte mystique cachée dèrriere une cascade.")
            print("\nAppuyez sur Entrée pour continuer...")
            input()
            res = 100
                
        elif gameState["inventaire"]["armure"]["id"] == "armure du combattant":
            print("Vous tentez de suivre le bouquetin mais votre armure vous ralentit de manière conséquente.")
            print("Vous perdez donc sa trace.")
            print("\nAppuyez sur Entrée pour continuer...")
            input()
            res = 13
    
    elif choix == "1":
        print("\nVous parvenez en bas de la montagne, à votre point de départ.")
        res = 16
    elif choix == "3":
        if combat(gameState, "le bouquetin") is True:
            print("\nVous tuez le bouquetin, sa fourrure vous permet de faire un manteau pour vous couvrir du froid.")
            print("\nVous obtenez 3 viandes de bouquetin")
            gameState["inventaire"]["manteau de fourrure"] = {"qualité": 1}
            gameState["inventaire"]["viande de bouquetin"] = {"quantité": 3}
            print("\nVoulez-vous changer d'arme ?")
            choix = "0"
            while choix == "0":
                choix : str = input("> ").lower()
                if choix == "oui" or choix == "o":
                    gameState["inventaire"]["arme"] = {"id": "massue", "atk" : {"nom" : "Charge frontale [dégats : 5, affaiblissement : 3]" , "dégat" : 5, "affaiblissement" : 3}, "atkspé" : {"nom" : "Ancrage des cîmes[dégats : 8]", "dégat" : 8} , "atkult" : {"nom" : "Martelage des pionniers[dégats : 16]" , "dégat" : 16 , "max" : 2 }}
                    print("\nArme changée.")
                elif choix == "non" or choix == "n":
                    print("\nArme non changée.")
                else:
                    choix = "0"


            print("\nAppuyez sur Entrée pour continuer...")
            input()
            res = 14
        else:
            print("\nLe bouquetin est plus fort que vous, vous tombez de la montagne en glissant.")
            print("\nAppuyez sur Entrée pour continuer...")
            gameState["vie"] = 50
            input()
            res = 49
    else:
        print("\nChoix invalide")
        res = 12
    
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res