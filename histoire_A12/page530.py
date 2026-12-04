import time
from ASCII.pikachu import ascii_pikachu
def page530(gameState: dict) -> int:     #chemin retour
    res: int = -2

    print("\nLe tigre est lassé et part.")
    time.sleep(2)
    print("\nVous décidez de continuer à avancer.")
    print("\nAprès 2 jours de mache, vous tombez d'épuisement dans la rivière.")
    time.sleep(2)
    print("\nVous vous réveillé dans une grotte accueillante et lumineuse où l'air y est respirable.")
    time.sleep(2)
    print("\nVos points de vie ont légèrement diminués.")
    gameState["vie"] -= 10
    time.sleep(2)
    ascii_pikachu()
    print("Un Pikachu sauvage vient vers vous pour vous donner à manger et vous faire un câlin.") 
    time.sleep(2)
    print("\n1 - Fuir    2 - Combattre")
    choix : str = input ("> ")
    if choix == "2":
        print("\nPikachu attaque éclair!!!")
        time.sleep(2)
        res = -1
    elif choix == "1":
        print("\nLorsque Pikachu baisse sa garde, vous décidez de fuir par l'entrée.")
        time.sleep(2)
        print("\nVotre défense immunitaire est affaiblie car vous avez attrapé le sida.")
        time.sleep(2)
        res = -1 
    else:
        res = 530
    return res