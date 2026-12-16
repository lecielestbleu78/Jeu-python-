import random
import time

#ca c est tous les mini jeux que l on peut faire dans la carte et aussi je veux pas d égalité donc on peut soit gagner soit perdre
def pierre_feuille_ciseaux():
    choix_valides : tuple = ("pierre", "feuille", "ciseaux")
    regles : dict = {
        "pierre": "ciseaux",
        "feuille": "pierre",
        "ciseaux": "feuille"
    }
    score_joueur : int = 0
    score_ordi : int = 0
    print("\n[Ordinateur] : Prêt pour 5 manches de pierre-feuille-ciseaux ?")
    time.sleep(1)
    for manche in range(1, 6):
        print(f"\n[Ordinateur] : Manche {manche}/5. Choisis pierre, feuille ou ciseaux.")
        choix : str = input(">").lower()
        while choix not in choix_valides:
            print("\n[Ordinateur] : Choix invalide, tape pierre, feuille ou ciseaux.")
            choix : str = input(">").lower()
        ordi : str = random.choice(choix_valides)
        time.sleep(1)
        print(f"\n[Ordinateur] : Je joue {ordi}.")
        if choix == ordi:
            print("\n[Ordinateur] : Égalité sur cette manche.")
        elif regles[choix] == ordi:
            score_joueur += 1
            print("\n[Ordinateur] : Bien joué, tu gagnes cette manche.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Cette manche est pour moi.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    manche_sup : int = 5
    while score_joueur == score_ordi:
        manche_sup += 1
        print(f"\n[Ordinateur] : Égalité, manche décisive {manche_sup}. Choisis pierre, feuille ou ciseaux.")
        choix : str = input(">").lower()
        while choix not in choix_valides:
            print("\n[Ordinateur] : Choix invalide, tape pierre, feuille ou ciseaux.")
            choix : str = input(">").lower()
        ordi : str = random.choice(choix_valides)
        time.sleep(1)
        print(f"\n[Ordinateur] : Je joue {ordi}.")
        if choix == ordi:
            print("\n[Ordinateur] : Toujours égalité.")
        elif regles[choix] == ordi:
            score_joueur += 1
            print("\n[Ordinateur] : Bien joué, tu prends l'avantage.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Je prends l'avantage.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    if score_joueur > score_ordi:
        print("\n[Ordinateur] : Tu as gagné la partie.")
        return 1
    else:
        print("\n[Ordinateur] : J'ai gagné la partie.")
        return 0


def partie_des():
    score_joueur : int = 0
    score_ordi : int = 0
    print("\n[Ordinateur] : 5 manches de dés, c'est parti.")
    time.sleep(1)
    for manche in range(1, 6):
        print(f"\n[Ordinateur] : Manche {manche}/5. Appuyez sur entrée.")
        input()
        de_joueur : int = random.randint(1, 6)
        de_ordi : int = random.randint(1, 6)
        time.sleep(1)
        print(f"\n[Ordinateur] : Tu as fait {de_joueur} et j'ai fait {de_ordi}.")
        if de_joueur == de_ordi:
            print("\n[Ordinateur] : Égalité.")
        elif de_joueur > de_ordi:
            score_joueur += 1
            print("\n[Ordinateur] : Tu prends la manche.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Je prends la manche.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    manche_sup : int = 5
    while score_joueur == score_ordi:
        manche_sup += 1
        print(f"\n[Ordinateur] : Égalité, manche décisive {manche_sup}. Appuyez sur entrée.")
        input()
        de_joueur : int = random.randint(1, 6)
        de_ordi : int = random.randint(1, 6)
        time.sleep(1)
        print(f"\n[Ordinateur] : Tu as fait {de_joueur} et j'ai fait {de_ordi}.")
        if de_joueur == de_ordi:
            print("\n[Ordinateur] : Toujours égalité.")
        elif de_joueur > de_ordi:
            score_joueur += 1
            print("\n[Ordinateur] : Tu prends l'avantage.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Je prends l'avantage.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    if score_joueur > score_ordi:
        print("\n[Ordinateur] : Victoire pour toi.")
        return 1
    else:
        print("\n[Ordinateur] : Victoire pour moi.")
        return 0


def pile_face():
    choix_valides : tuple = ("pile", "face")
    score_joueur : int = 0
    score_ordi : int = 0
    print("\n[Ordinateur] : 5 manches à pile ou face.")
    time.sleep(1)
    for manche in range(1, 6):
        print(f"\n[Ordinateur] : Manche {manche}/5. Choisis pile ou face.")
        choix : str = input(">").lower()
        while choix not in choix_valides:
            print("\n[Ordinateur] : Tape pile ou face.")
            choix : str = input(">").lower()
        piece : str = random.choice(choix_valides)
        time.sleep(1)
        print(f"\n[Ordinateur] : La pièce tombe sur {piece}.")
        if choix == piece:
            score_joueur += 1
            print("\n[Ordinateur] : Bien vu, point pour toi.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Raté, point pour moi.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    manche_sup : int = 5
    while score_joueur == score_ordi:
        manche_sup += 1
        print(f"\n[Ordinateur] : Égalité, manche décisive {manche_sup}. Choisis pile ou face.")
        choix : str = input(">").lower()
        while choix not in choix_valides:
            print("\n[Ordinateur] : Tape pile ou face.")
            choix : str = input(">").lower()
        piece : str = random.choice(choix_valides)
        time.sleep(1)
        print(f"\n[Ordinateur] : La pièce tombe sur {piece}.")
        if choix == piece:
            score_joueur += 1
            print("\n[Ordinateur] : Bien vu, tu prends l'avantage.")
        else:
            score_ordi += 1
            print("\n[Ordinateur] : Raté, je prends l'avantage.")
        print(f"\n[Ordinateur] : Score : toi {score_joueur} - moi {score_ordi}")
        time.sleep(1)
    if score_joueur > score_ordi:
        print("\n[Ordinateur] : Tu remportes la partie.")
        return 1
    else:
        print("\n[Ordinateur] : Je remporte la partie.")
        return 0
