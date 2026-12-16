import random
import time
from OUTILS.jeux_carte import partie_des, pierre_feuille_ciseaux, pile_face


def coffre(gameState : dict):
    #fonction de dialogue principalement entre nous et qqn d autre avec questions et indices
    indices_texte = (
        "Je brille dans la nuit.",
        "Mes racines plongent profondément dans la terre.",
        "Nous sommes riches aussi de nos défauts."
    )
    combinaison = ("Étoile", "Arbres", "Perfection")
    print("\nVous décidez de tenter d'ouvrir le coffre.")
    time.sleep(1)
    print("\nTrois cadenas ferment le coffre et vous devez trouver la bonne combinaison pour l'ouvrir.")
    time.sleep(2)
    print("\nUn petit écran s'allume et vous demande si vous souhaiter jouer.")
    time.sleep(2)
    print("\n1 - Accepter    2 - Refuser")
    choix : str = input(">")
    while choix != "1" and choix != "2":
        choix : str = input(">")
    if choix == "1":
        print("\nL'écran ouvre un portail et vous êtes transporté dans un mini-jeu.")
        time.sleep(2)
        print("\nVous atterrissez en haut d'une montagne et trois immenses cadenas flottent devant vous.")
        time.sleep(2)
        print("\nUne prêtresse apparaît et vous explique les règles du jeu.")
        time.sleep(2)
        print(f"\n[Prêtresse] : Bienvenue {gameState['nom']}, je suis la gardienne du coffre. ")
        time.sleep(2)
        print("\n[Prêtresse] : Pour ouvrir le coffre, vous devez trouver la bonne combinaison.")
        time.sleep(2)
        print("\n[Prêtresse] : Pour cela, vous devrez résoudre trois énigmes (avec trois chances par énigme). Vous pouvez demander un indice, mais vous n'en aurez que deux.")
        time.sleep(2)
        print("\n[Prêtresse] : Commençons, la première énigme est la suivante :")
        time.sleep(2)
        print("\n[Prêtresse] : Pour les uns qui voyages, je suis un guide, pour d'autres qui sont savant, je suis un problème, et pour le businessman, elles étaient de l'or. Qui suis-je ?")
        essais : int = 3
        reponse : str = ""
        indices : int = 2
        while essais > 0 and reponse != combinaison[0]:
            reponse : str = input(">").capitalize()
            if reponse == "Indice":
                essais += 1
                print("[Vous] : Je souhaite un indice.")
                time.sleep(1)
                if indices > 0:
                    print(f"\n[Prêtresse] : {indices_texte[0]}")
                    indices -= 1
                    if indices == 0:
                        print("\n[Prêtresse] : Vous n'avez plus d'indices.")
                else:
                    print("\n[Prêtresse] : Vous n'avez plus d'indices.")
            essais -= 1
        if reponse == combinaison[0]:
            print("\n[Prêtresse] : Bien joué, vous avez trouvé le premier code.")
            time.sleep(2)
            print("\n[Vous] : Super, je vais continuer.")
            time.sleep(2)
            print("\n[Prêtresse] : La deuxième énigme est la suivante :")
            time.sleep(2)
            print("\n[Prêtresse] : Je suis la puissance qui lentement épouse le ciel. Qui sommes-nous ?")
            essais : int = 3
            reponse : str = ""
            while essais > 0 and reponse != combinaison[1]:
                reponse : str = input(">").capitalize()
                if reponse == "Indice":
                    essais += 1
                    print("[Vous] : L'indice s'il vous plaît.")
                    time.sleep(1)
                    if indices > 0:
                        print(f"\n[Prêtresse] : {indices_texte[1]}")
                        indices -= 1
                        if indices == 0:
                            print("\n[Prêtresse] : Vous n'avez plus d'indices.")
                    else:
                        print("\n[Prêtresse] : Vous n'avez plus d'indices.")
                essais -= 1
            if reponse == combinaison[1]:
                print("\n[Prêtresse] : Bien joué, vous avez trouvé le deuxième code.")
                time.sleep(2)
                print("\n[Vous] : Continuons.")
                time.sleep(2)
                print("\n[Prêtresse] : Et pour finir, voici la dernière énigme :")
                time.sleep(2)
                print("\n[Prêtresse] : Je suis atteinte lorsqu'il n'y a plus rien a retirer. Qui suis-je ?")
                essais : int = 3
                reponse : str = ""
                while essais > 0 and reponse != combinaison[2]:
                    reponse : str = input(">").capitalize()
                    if reponse == "Indice":
                        essais += 1
                        print("[Vous] : L'indice s'il vous plaît.")
                        time.sleep(1)
                        if indices > 0:
                            print(f"\n[Prêtresse] : {indices_texte[2]}")
                            indices -= 1
                            if indices == 0:
                                print("\n[Prêtresse] : Vous n'avez plus d'indices.")
                        else:
                            print("\n[Prêtresse] : Vous n'avez plus d'indices.")
                    essais -= 1
                if reponse == combinaison[2]:
                    print("\n[Prêtresse] : Bien joué, vous avez trouvé le dernier code.")
                    time.sleep(2)
                    print("\n[Prêtresse] : Vous avez trouvé la combinaison.")
                    time.sleep(1)
                    print("\n[Prêtresse] : Le coffre s'ouvre et vous découvrez une carte.")
                    time.sleep(1)
                    print("\n[Vous] : Une carte ?")
                    time.sleep(1)
                    points : int = carte()
                    #appel de la fonction carte (pour map) qui compte le nombre de victoires sur 3 face a l ordi
                    if points >= 2:
                        print("\n[Prêtresse] : Vous avez vaincu mes épreuves, en guise de récompense je vous offre le sabre d'Izanagi.")
                        time.sleep(2)
                        choix = "0"
                        print("\nVoulez-vous changer d'arme ?")
                        while choix == "0":
                            
                            choix : str = input("> ").lower()
                            if choix == "oui" or choix == "o":
                                gameState["inventaire"]["arme"] = {"id": "sabre d'Izanagi", "atk" : {"nom" : "Lune sanglante [dégats : 12, affaiblissement : 7]" , "dégat" : 12, "affaiblissement" : 7}, "atkspé" : {"nom" : "Sentence des morts [dégats : 14]", "dégat" : 14} , "atkult" : {"nom" : "Yomi no Kuni [dégats : 60]" , "dégat" : 60 , "max" : 1}}
                                print("\nArme changée.")
                            elif choix == "non" or choix == "n":
                                print("\nArme non changée.")
                            else:
                                choix = "0"
                    else:
                        print("\n[Prêtresse] : Vous avez échoué à la seconde partie des épreuves, dommage pour vous.")
                        time.sleep(2)
                        print("\nMalgré cela, je vous offre en récompense je vous donne le bâton de Yomotsu-shikome")
                        time.sleep(2)
                        choix = "0"
                        print("\nVoulez-vous changer d'arme ?")
                        while choix == "0":
                            choix : str = input("> ").lower()
                            if choix == "oui" or choix == "o":
                                gameState["inventaire"]["arme"] = {"id": "bâton de Yomotsu-shikome", "atk" : {"nom" : "Châtiment spectral [dégats : 9]" , "dégat" : 9}, "atkspé" : {"nom" : "Cri des maudits [dégats : 12]", "dégat" : 12} , "atkult" : {"nom" : "Yomotsu no Ōja [dégats : 15, poison : 4]" , "dégat" : 15 , "max" : 1 , "poison" : 4}}
                                print("\nArme changée.")
                            elif choix == "non" or choix == "n":
                                print("\nArme non changée.")
                            else:
                                choix = "0"
                else:
                    print("\n[Prêtresse] : Vous avez échoué si près du but.")
                    time.sleep(1)
            else:
                print("\n[Prêtresse] : Raté, vous avez échoué.")
                time.sleep(1)
        else:
            print("\n[Prêtresse] : Vous n'avez pas trouvé la combinaison.")
            time.sleep(1)
    else:
        print("\nVous décidez de ne pas jouer et de continuer votre aventure.")
        time.sleep(2)


def carte():
    print("\nLa carte vous montre deux emplacements.")
    time.sleep(1)
    print("\n1 - Y aller    2 - Ne pas y aller")
    choix : str = input(">")
    while choix != "1" and choix != "2":
        choix : str = input(">")
    if choix == "1":
        points : int = mini_carte()
        #appel de la fonction pour toujours le nombre de points
        return points
    else:
        print("\nVous décidez de ne pas y aller et de continuer votre aventure.")
        time.sleep(2)
        return 0


def afficher_carte(carte, position_joueur, jeux, deplacements, jeux_fait):
    #fonction pour afficher la carte parce flem de reecrire ca plusieurs fois
    print("\n" * 7)
    for y in range(len(carte)):
        for x in range(len(carte[y])):
            if (x, y) == position_joueur:
                print("P", end=" ")
            elif (x, y) in jeux:
                print("J", end=" ")
            else:
                print(carte[y][x], end=" ")
        print()


def mini_carte():
    #fonction de la carte et des minis jeux
    # Carte du jeu (28 colonnes x 16 lignes)
    # Légende :
    # # : Mur d'enceinte
    # . : Herbe (franchissable)
    # T : Arbre (obstacle)
    # ~ : Sable (franchissable)
    # C : Cactus (obstacle)
    # = : Eau / Rivière (obstacle)
    # H : Pont (franchissable)
    # ^ : Rocher / Montagne (obstacle)
    carte = (
        "############################",
        "#......T........~~~~~~~~~~~~#",
        "#..T............~~~~C~~~~~~~#",
        "#........T......~~~~~~~~C~~~#",
        "#...............~~~~~~~~~~~~#",
        "#.T....T........~~~~~~C~~~~~#",
        "#...............~~~~~~~~~~~~#",
        "=========H===========H======",
        "#...............^^^^........#",
        "#...T...........^^....^^^...#",
        "#...............^.....^.^...#",
        "#.......T.............^.....#",
        "#.....................^^^...#",
        "#..T...........^^^..........#",
        "#..............^............#",
        "############################"
    )
    obstacles : tuple = ("#", "T", "C", "=", "^")
    jeux : list = [(4, 12), (24, 2), (23, 10)]

    obstacles_positions : list = []
    for y in range(len(carte)):
        for x in range(len(carte[y])):
            if carte[y][x] in obstacles:
                obstacles_positions.append((x, y))
    deplacements : int = 0
    jeux_fait : int = 0
    mouvements = {
        "z": (0, -1),
        "s": (0, 1),
        "q": (-1, 0),
        "d": (1, 0)
    }
    position_joueur : tuple = (1, 1)
    points : int = 0

    afficher_carte(carte, position_joueur, jeux, deplacements, jeux_fait)
    print("\nLégende : P = Joueur, J = Jeu, # = Mur, T = Arbre, C = Cactus, = = Eau / Rivière, ^ = Rocher")
    while jeux_fait != 3:
        print("\nOù voulez-vous aller ? (haut : Z, bas : S, gauche : Q, droite : D, ou K pour kitter)")
        choix : str = input(">").lower()
        while choix not in mouvements and choix != "k":
            choix : str = input(">").lower()
        if choix in mouvements:
            mouvement = mouvements[choix]
            position_f = (position_joueur[0] + mouvement[0], position_joueur[1] + mouvement[1])
            if position_f in obstacles_positions:
                print("\nVous ne pouvez pas vous rendre sur cette case.")
                time.sleep(1)
                position_f = position_joueur
            else:
                deplacements += 1
                if position_f in jeux:
                    print("\nAppuyez sur e pour jouer ou sur i pour ignorer.")
                    choix : str = input(">").lower()
                    while choix != "e" and choix != "i":
                        choix : str = input(">").lower()
                    if choix == "e":
                        if position_f == (4, 12):
                            points += partie_des()
                        elif position_f == (24, 2):
                            points += pierre_feuille_ciseaux()
                        elif position_f == (23, 10):
                            points += pile_face()
                        jeux.remove(position_f)
                        jeux_fait += 1
            position_joueur = position_f
            afficher_carte(carte, position_joueur, jeux, deplacements, jeux_fait)
        elif choix == "k":
            jeux_fait = 3
    return points




