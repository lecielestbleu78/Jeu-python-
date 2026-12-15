from OUTILS.masque import masque
from ASCII.grotte import ascii_grotte
import time
def page100(gameState: dict) -> int:
    res: int = -2
    print("\nVous entrez dans la grotte et vous y enfoncez,")
    time.sleep(1)
    ascii_grotte()
    print("\nUne lueur au fond de celle ci vous attire mais en vous approchant vous tombez sur une épée rouillée à vos pieds.")
    print("\n1 - Ramasser l'épée rouillée      2 - Continuer votre chemin sans y prêter attention.")
    choix : str = input(">")
    if choix == "1" :
        gameState["inventaire"]["arme"]= {"id" : "épée rouillée", "atk" : {"dégat" : 6,  "nom" : "fente éclair"} ,
                                                                    "atkspé" : {"dégat" : 1, "nom" : "brise armure", "affaiblissement" : 6},
                                                                    "atkult" : {"dégat" : 20, "nom" : "danse des lames", "max" : 1}}
        res = 107
    elif choix == "2":
        res = 107
    else :
        res = 100
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res
        
