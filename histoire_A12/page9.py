import time
from OUTILS.combat import combat
from OUTILS.masque import masque
from ASCII.rat import ascii_rat
def page9(gameState: dict) -> int:     #extérieur
    res: int = -2

    print("\nVous remarquez qu'un sac était fournit avec l'équipement.")
    time.sleep(1)
    print("\nCe sac contient plusieurs objet : un masque, une montre et un canif")
    
    gameState["inventaire"]["masque"] = {"durabilité": 200}
    gameState["inventaire"]["montre"] = {"qualité": 1}
    gameState["inventaire"]["arme"] = {"id": "canif", "atk" : {"nom" : "coup bas" , "dégat" : 5}, "atkspé" : {"nom" : "lame cachée", "dégat" : 5} , "atkult" : {"nom" : "baiser d'acier" , "dégat" : 15 , "max" : 1 }}
    
    print("\nAppuyez sur Entrée pour continuer...")
    input()
    res = 10
    ascii_rat()
    if combat(gameState,"le rat") is False :
        res = -1
    masque(gameState)
    return res