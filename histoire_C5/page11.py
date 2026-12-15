import time
from OUTILS.masque import masque

def page11(gameState: dict) -> int:     #chemin
    res: int = -2
    carte = r"""
╔══════════════════════════════════════════════════════════════════════╗
║                        CARTE DES TERRES INCONNUES                    ║
╚══════════════════════════════════════════════════════════════════════╝

         &&& &&                /\                                           
       &&\/&\|&@&&            /  \    /\                                        
       &_--()&\|&~           /    \  /  \          ~~~~~~~~~~~~~~~              
          _|||_             /______\/____\         ~  LA VALLÉE  ~            
      [1] LA FORÊT          [2] LES MONTAGNES      ~~~~~~~~~~~~~~~           
    (Sentier obscur)       (Chemin périlleux)       [3] (Plaines)             
            \                      |                      /
             \                     |                     /
              \                    |                    /
               \                   |                   /
                +------------------+------------------+
                                   |
                                   v
                           +---------------+
                           | Vous êtes ici |
                           |  Croisée des  |
                           |    chemins    |
                           +---------------+


"""
    print("\nVous vous engagez sur un chemin surement construit pendant l'ère Cénozoïque.")
    time.sleep(2)
    print(carte)
    time.sleep(1)
    print("\nTrois chemins s'offrent à vous : ")
    print("\n1 - Forêt sombre   2 - Montagne enneigée   3 - Vallée")
    
    choix: str = input("> ")
    
    if choix == "1":
        res = 20
    elif choix == "2":
        res = 12
    elif choix == "3":
        res = 50
    else:
        print("Choix invalide")
        res = 11
    
    
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res

