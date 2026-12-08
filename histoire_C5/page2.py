import time
from ASCII.chargement_armure import run_loading


def page2(gameState: dict) -> int:  # choix du stuff
    res: int = -2

    print("\nVous acceptez de partir pour tenter d'assurer la survie de votre peuple.")
    time.sleep(1)
    print("\nAvant de franchir les sas de sécurité, vous devez choisir votre équipement.")
    print("\n1 - Armure éclaireur (plus léger et plus agile)")
    print("\n2 - Armure du combattant (lent et puissant)")

    choix: str = input("> ").strip()

    if choix == "1":
        gameState["inventaire"]["armure"] = {
            "id": "armure éclaireur",
            "agilité": 1,
            "force": 6,
        }
        print("\nVous équipez l'Armure éclaireur.")
        time.sleep(0.6)
        run_loading("scout", duration=7.0)
        res = 4
    elif choix == "2":
        gameState["inventaire"]["armure"] = {
            "id": "armure du combattant",
            "agilité": 3,
            "force": 10,
        }
        print("\nVous équipez l'Armure du combattant.")
        time.sleep(0.6)
        run_loading("heavy", duration=7.0)
        res = 4
    else:
        print("Choix invalide.")
        res = 2

    return res