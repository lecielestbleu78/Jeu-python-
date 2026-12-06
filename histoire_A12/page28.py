from OUTILS.masque import masque
import time
def page28(gameState: dict) -> int:
    res: int = -2
    print("\n\n\n\n\n\n\n\n")
    print("\nVous tombez et glissez dans le tunnel, plus loins celui ci vous ramène dans un tunnel plus praticable")
    print("\nUne légère lueur vous permet alors de comprendre que vous êtes revenu à votre point de départ")
    time.sleep(2)
    res = 23
    masque(gameState)
    return res