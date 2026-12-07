import time

from OUTILS.text_prog import texte_asc
from ASCII.smile import smile
def page5(gameState: dict) -> int:     #ascenceur 2
    res: int = -2

    texte_asc("Bonjour Conquérant 312")
    time.sleep(1)
    texte_asc("Quel langage n'est pas un langage de programmation : ")
    texte_asc("1 - Python   2 - HTML   3 - C++   4 - PHP")

    choix: str = input("> ")

    if choix == "1" or choix == "3" or choix == "4":
        texte_asc("Mauvaise réponse ")
        time.sleep(0.5)
        smile()
        time.sleep(2)
        print("\nL'ascenceur chute.")
        print("\nVous mourrez de celle-ci.")
        time.sleep(2)
        res = -1   # Vous mourrez
    elif choix == "2":
        print("\nVous parvenez à bon port à l'extérieur de la cité.")
        res = 9
    else:
        print("\nChoix invalide.")
        res = 5
    
    return res