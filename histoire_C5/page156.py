import time
from OUTILS.text_prog import texte_asc
from OUTILS.qte import qte
from ASCII.victory import victory_animee
from OUTILS.combat import combat
def page156(gameState: dict) -> int :
    res: int = -2
    time.sleep(1)
    print("\nVous continuez votre chemin en vous enfonçant encore plus dans la grotte.")
    time.sleep(1)
    print("\nSoudainement, une porte imposante apparait face à vous.")
    print("\n1 - L'ouvrir    2 - Continuer le chemin")
    choix : str = input("> ")
    if choix == "1":
        texte_asc("Vous entrez...")
        print("\n")
        texte_asc("Une imposante statue de pierre se tient fièrement devant vous.")
        print("\n")
        texte_asc("Tout d'un coup, elle se met à bouger...")
        print("\n")
        
        text = """  Cinq coffres identiques s'alignaient là, numérotés de un à cinq, et un seul renfermait le butin tandis que les quatre autres ne contenaient que du vide,

et chacun des cinq gardiens ne pouvait être qu'entièrement sincère sur ses deux affirmations ou entièrement menteur sur les deux sans jamais alterner.

Le premier gardien soutenait que le trésor dormait dans un coffre pair et que le deuxième gardien disait toujours vrai.

Le deuxième assurait que le coffre un était vide et que si le butin se trouvait en quatre, alors le cinquième gardien mentait sur chacune de ses paroles.

Le troisième affirmait que le premier et le cinquième gardien avaient des statuts opposés et que le trésor n'était pas en cinq.

Le quatrième prétendait que le trésor ne se cachait ni en un ni en trois et que le troisième gardien n'avait pas menti sur sa seconde remarque.

Enfin, le cinquième déclarait que le butin reposait en trois ou en cinq et que le quatrième gardien avait menti sur sa première assertion."""
        texte_asc(text)
        time.sleep(1)
        choix : str = input(">").strip().lower()
        if choix == "coffre 4" or choix == "4":
            print("\n")
            texte_asc("Tu as réussi, bien joué...")
            print("\n")
            texte_asc("Je t'accorde en échange un voeu.")
            print("\n Que voulez-vous :")
            print("\n1 - Vivre en paix avec votre famille dans la partie cachée de la grotte    2 - Devenir l'homme le plus puissant du monde    3 - Vivre avec toute votre cité dans cette grotte")
            choix : str = input("> ")
            if choix == "1":
                print("\nVotre famille apparait instantanément à coté de vous.")
                time.sleep(2)
                print("\nLa statue soulève son trône et une trappe apparait dans le sol.")
                time.sleep(2)
                print("\nVous l'ouvrez et un monde magique se présente en face de vous.")
                time.sleep(2)
                victory_animee()
                res = 0
            elif choix == "2":
                print("\nLa statue lève les bras et dis soudain:")
                time.sleep(1)
                texte_asc("L'égoïsme est le poison de l'amitié. Balzac")
                time.sleep(2)
                print("la statue vous attrape et vous tue.")
                time.sleep(2)
                res = -1
            elif choix == "3":
                print("\nNous devons apprendre à vivre ensemble en tant que frère ou périr ensemble en tant que fou. MLK")
                time.sleep(2)
                print("\nToute votre cité se retrouve directement près de vous.")
                time.sleep(2)
                print("\nLa statue vous téléporte dans une magnifique forêt où l'air est respirable.")
                time.sleep(2)
                victory_animee()
                res = 0
            
        else:
            print("\nLa statue commence à sourir.")
            time.sleep(2)
            print("\nElle se redresse, avance vers vous...")
            time.sleep(2)
            print("\nVous comprenez que bien trop tard que vous aviez tort.")
            time.sleep(2)
            print("\nElle lève le pied et vous écrase.")
            time.sleep(2)
            res = -1
    elif choix == "2":
        print("\nVous continuez à marcher.")
        time.sleep(1)
        print("\nUn écran tactile apparait près de vous.")
        time.sleep(1)
        if qte(25) is True:
            print("\nUne porte s'ouvre devant vous...")
            time.sleep(2)
            print("\nElle cachait une immense forêt préservée de l'enfer")
            time.sleep(2)
            print("\nVous décidez de rentrer à la cité pour ramner tous les habitants.")
            time.sleep(2)
            victory_animee()
            res = 0
        else:
            print("\nVous échouez, mais l'ordinateur vous donne une seconde chance.")
            time.sleep(1)
            if qte(30) is True:
                print("\nUn squelette apparait.")
                if combat(gameState, "le squelette") is True:
                    print("\nUne porte s'ouvre devant vous...")
                    time.sleep(2)
                    print("\nElle cachait une immense forêt préservée de l'enfer")
                    time.sleep(2)
                    print("\nVous décidez de rentrer à la cité pour ramener tous les habitants.")
                    time.sleep(2)
                    victory_animee()
                    res = 0
                else:
                    res = -1
            else:
                print("\nLe jeu s'éteint.")
                time.sleep(1)
                print("\nUn squelette apparait et vous prend de vitesse.")
                time.sleep(2)
                print("\nVous mourrez.")
                time.sleep(2)
                
                res = -1
    else :
        res = 156
    return res
        
