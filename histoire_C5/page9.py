import time
from OUTILS.combat import combat
from OUTILS.masque import masque

def page9(gameState: dict) -> int:     #extérieur
    res: int = -2

    print("\nVous remarquez qu'un sac était fournit avec l'équipement.")
    time.sleep(1)
    print("\nCe sac contient plusieurs objet : un masque, une montre et un canif")
    
    gameState["inventaire"]["masque"] = {"durabilité": 200}
    gameState["inventaire"]["montre"] = {"qualité": 1}
    if "arme" not in gameState["inventaire"]:
            gameState["inventaire"]["arme"] = {"id": "canif", "atk" : {"nom" : "coup bas [dégat: 5, affaiblissement : 3]" , "dégat" : 5, "affaiblissement" : 3}, "atkspé" : {"nom" : "lame cachée [dégat: 5]", "dégat" : 5} , "atkult" : {"nom" : "baiser d'acier [dégat: 10, poison : 2]" , "dégat" : 10 , "max" : 1 , "poison" : 2}}
    
    print("\nAppuyez sur Entrée pour continuer...")
    input()
    res = 10
    if combat(gameState,"le rat") is False :
        res = -1
    masque(gameState)
    return res