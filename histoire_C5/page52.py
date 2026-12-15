import time
from ASCII.gobelin import ascii_gobelin
from OUTILS.masque import masque
from ASCII.tigre import ascii_tigre
from OUTILS.combat import combat
def page52(gameState: dict) -> int:     #vallée 2
    res: int = -2
    
    
    if gameState["inventaire"]["armure"]["id"] == "armure éclaireur":
        time.sleep(1)
        ascii_gobelin()
        time.sleep(2)
        print("\nLes gobelins se montrent étonnemment chaleureux et vous proposent à boire.")
        print("\nPendant la conversation, vous comprenez l'existence d'une caverne mystique.")
        time.sleep(1)
        print("\nAprès 1 heure, vous décidez de partir : ")
        print("\n1 - Continuer    2 - Revenir sur vos pas")
        choix : str = input ("> ")
        if choix == "1":
            print("\nA la sortie du village vous tombez sur un os de gobelin")
            print("\n1 - Le rammasser    2 - Tirer dedans")
            choix : str = input ("> ")
            if choix == "1":
                gameState["inventaire"]["os"] = "os de gobelin"
            res = 53
            print("\nVous continuer à marcher le long de la rivière.")
            
            ascii_tigre()
            print("\nSubitement, un tigre du bengale se dresse devant vous :")
    
        elif choix == "2":
            res = 60
        else:
            res = 52
    elif gameState["inventaire"]["armure"]["id"] == "armure du combattant":
        print("\nVotre tenue effraye les gobelins qui vous attaquent par surprise.")
        time.sleep(1)
        if combat(gameState, "les gobelins"):
            print("\nLe combat était acharné et vous avez su combler votre position défaillante.")
            time.sleep(1)
            print("\nVous parvenez à éliminer tous les gobelins et vous brulez leur village.")
        else:
            res = -1

        print("\nAppuyez sur Entrée pour continuer...")
        input()
        print("\nVous tombez sur un os de gobelin")
        print("\n1 - Le rammasser    2 - Tirer dedans")
        choix : str = input ("> ")
        if choix == "1":
              gameState["inventaire"]["os"] = "os de gobelin"
        res = 53
        print("\nVous continuer à marcher le long de la rivière.")
        ascii_tigre()
        print("\nSubitement, un tigre du bengale se dresse devant vous :")
    etat_masque = masque(gameState)
    if etat_masque == 0:
        res = -1
    return res