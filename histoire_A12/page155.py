import time
from OUTILS.masque import masque
def page155(gamestate: dict) -> int :
    res: int = -2
    print("\nTrois batiments se dressent devant vous.")
    time.sleep(1)
    print("\n1 - La forge    2 - La bibliothèque    3 - Le centre d'acherie")
    choix : str = input("> ")
    if choix == "1":
        print("\nLa forge réalise des objets sur commande, donc elle n'est pas très bien garnie.")
        time.sleep(2)
        print("\nVous trouvez quand même dans un recoin une paire de dague de l'ombre.")
        gameState["inventaire"]["arme"] = {"id": "dague de l'ombre", "atk": {"dégat": 4, "nom": "entaille des morts"}, "atk spé": {"dégat": 7, "nom": "pourfendeur clandestin"}, "atk ult": {"dégat": 13, "nom": "jugement d'Hadès"}}
        time.sleep(1)
        res= 156
    elif choix == "2":
        print("\nLa bibliothèque est vieille mais toujours bien propre.")
        time.sleep(1)
        print("\nVous trouvez dans un coin un livre sur un dieu grec")
        res = 156
        time.sleep(1)
    elif choix == "3":
        print("\nEn entrant dans le centre de formation, vous tombez sur plein d'armes d'entrainement.")
        time.sleep(2)
        print("\nVous trouvez dans les vestiaires un arc  ancien et des flèches")
        gameState["inventaire"]["arme"] = {"id": "arc ancien", "atk": {"dégat": 5, "nom": "flèche ardente"}, "atk spé": {"dégat": 6, "nom": "oeil de Thésée"}, "atk ult": {"dégat": 10, "nom": "pluie des esprits"}}
        time.sleep(1)
        res = 156
    else :
        res = 155
    masque(gameState)
    return res
        