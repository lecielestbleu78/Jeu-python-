from OUTILS.masque import masque
from OUTILS.mastermind import mastermind
import time
def page22(gameState: dict) -> int :
    res: int = -2
    
    print("\nAlors que vous êtes déjà bien enfoncé dans la forêt vous voyez au loin un immense arbre qui se détache de la cime.")
    time.sleep(2)
    print("\n1 - Vous rendre au pied de l'arbre      2 - Essayer de grimper l'abre      3 - Retourner sur vos pas à l'entrée de la forêt      4 - Continuer votre chemin")
    choix : str = input("> ")
    if choix == "1":
        res = 23
        print("\nVous arrivez sous l'arbre et repérez une entrée dans son tronc dans laquelle vous vous engouffrez.")
        time.sleep(2)
        print("\nCette voie vous mène à un complexe réseau de grotte dans les racines de l'arbre.")
        time.sleep(2)
    elif choix == "2":
        print("\nVous commencez à vous agripper à l'arbre...")
        time.sleep(1)
        if gameState["inventaire"]["armure"]["id"] == "armure du combattant" :
            print("\nVous êtes beaucoup trop lourd avec votre armure de combat et une branche cède sous votre poids.")
            time.sleep(2)
            print("\nVous tombez au sol et perdez 40 PV")
            gameState["vie"] -= 40
            time.sleep(1)
            res =23
        elif gameState["inventaire"]["armure"]["id"] == "armure éclaireur" :
            print("\nVous parvenez à atteindre le haut de l'arbre grâce à votre agilité et observez la vue.")
            time.sleep(2)
            print("\nDe la haut vous distinguez l'entrée de la grotte de laquelle vous êtes partie,")
            time.sleep(1)
            print("\nLes montagnes au loin, et une rivière qui coule dans une vallée voisine, au coeur de la forêt vous voyez de la fumée.")
            time.sleep(1)
            if gameState["coffre1"] == 1:
                gameState["coffre1"] -= 1
                print("\nIl y aussi un petit coffre en haut de l'arbre avec un code, le coffre est fermé mais vous essayez de le craquer")
                if mastermind(6) == True :
                    time.sleep(1)
                    print("\nA l'intérieur du coffre se trouve une petite fiole avec une inscirption dessus qui mentionne 'potion de force'\nVous décidez de la boire et gagnez 7 de force")
                    gameState["force"] += 7
                    time.sleep(1)
            print("\nVous finissez par redescendre au pied de l'arbre.")
            time.sleep(1)
            res = 22
    elif choix == "3":
        res= 11
        print("\nVous retournez sur vos pas.")
        time.sleep(1)
    elif choix == "4":
        print("\nVous continuez votre chemin et tombez nez à nez avec un immense feu de forêt causé par un dragon qui vous survole.")
        time.sleep(2)
        res=27
    else:
        res =22
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res