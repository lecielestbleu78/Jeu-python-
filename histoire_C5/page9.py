import time
from OUTILS.combat import combat
from OUTILS.masque import masque
from ASCII.rat import ascii_rat
def page9(gameState: dict) -> int:     #extérieur
    res: int = -2
    time.sleep(1)
    print("\nVous remarquez qu'un sac était fournit avec l'équipement.")
    time.sleep(1)
    print("\nCe sac contient plusieurs objet : un masque, une montre et un canif")
    
    gameState["inventaire"]["masque"] = {"durabilité": 200}
    gameState["inventaire"]["montre"] = {"qualité": 1}
    if "arme" not in gameState["inventaire"]:
            gameState["inventaire"]["arme"] = {"id": "canif", "atk" : {"nom" : "Coup bas [dégats : 5, affaiblissement : 3]" , "dégat" : 5, "affaiblissement" : 3}, "atkspé" : {"nom" : "Lame cachée [dégats : 5]", "dégat" : 5} , "atkult" : {"nom" : "Baiser d'acier [dégats : 10, poison : 2]" , "dégat" : 10 , "max" : 1 , "poison" : 2}}
    
    print("\nAppuyez sur Entrée pour continuer...")
    input()
    res = 10
    ascii_rat()
    if combat(gameState,"le rat") is False :
        res = -1
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res