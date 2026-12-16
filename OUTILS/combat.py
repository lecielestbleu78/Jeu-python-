"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat
"""


# LES MONSTRES COMME LE JOUEUR PEUVENT (clés à mettre dans un dictionnaire d'attaque) :
#   se soigner                              avec ["soin"] = x
#   augmenter leurs dégâts jusqu'à la fin   avec ["buff"] = x
#   empoisonner l'adversaire                avec ["poison"] = x      (x dégâts par tour, jusqu'à la fin du combat)
#   baisser les dégâts de l'adversaire      avec ["affaiblissement"] = x  (sur sa prochaine attaque)
#   soigner l'adversaire                    avec un dégât négatif


import random
import time


def nombre_effet(attaque: dict, effet: str) -> float:
    """Retourne la valeur d'un effet d'une attaque, ou 0 si l'attaque n'a pas cet effet."""
    res: float = 0
    if effet in attaque:
        res = attaque[effet] * 1   # "* 1" transforme un True en 1 (ex : "affaiblissement": True)
    return res


def barre_de_vie(vie: float) -> str:
    """Retourne une barre de '|' (1 barre = 10 points de vie, jamais négative)."""
    res: str = "|" * int((max(vie, 0) + 9) / 10)
    return res


def demander_choix(compteuratkult: int, maxatkult: int) -> str:
    """Redemande tant que le choix est invalide (ou que l'attaque ultime est épuisée)."""
    res: str = ""
    valide: bool = False
    while not valide:
        choix: str = input(">").strip()
        if choix == "1" or choix == "2" or choix == "4":
            valide = True
        elif choix == "3":
            if compteuratkult < maxatkult:
                valide = True
            else:
                print("Cette attaque n'est plus disponible")
        else:
            print("Choix non reconnu (tapez 1, 2, 3 ou 4)")
        res = choix
    return res


def lancer_attaque(attaque: dict, attaquant: dict, defenseur: dict, esquive_reussie: bool) -> None:
    """
    Résout UNE attaque (celle du joueur ou celle du monstre, c'est le même code).
    attaquant et defenseur sont des dictionnaires de combat :
        "joueur" (bool), "vie", "bonus" (force + buffs), "poison", "affaiblissement"
    """
    joueur_attaque: bool = attaquant["joueur"]

    # ---------- dégâts de l'attaque ----------
    degat: float = 0
    a_un_degat: bool = "dégat" in attaque
    if a_un_degat:
        degat = attaque["dégat"]
        if degat >= 0:
            affaiblissement: float = attaquant["affaiblissement"]
            degat = max(0, degat + attaquant["bonus"] - affaiblissement)
            if affaiblissement > 0:
                if joueur_attaque:
                    print("> Vous êtes affaibli : vos dégâts baissent de", affaiblissement)
                else:
                    print("> L'ennemi est affaibli : ses dégâts baissent de", affaiblissement)

    # ---------- effets sur l'adversaire (annulés si le joueur esquive) ----------
    if esquive_reussie:
        print("> Vous esquivez avec succès l'attaque ennemie")
    else:
        if degat > 0:
            defenseur["vie"] -= degat
            if joueur_attaque:
                print("> Cela inflige", degat, "dégâts à l'ennemi")
            else:
                print("> Cela vous inflige", degat, "dégâts")
        elif degat < 0:
            defenseur["vie"] -= degat   # dégât négatif = l'adversaire est soigné
            if joueur_attaque:
                print("> Cela soigne l'ennemi de", -degat, "points de vie")
            else:
                print("> Cela vous soigne de", -degat, "points de vie")
        elif a_un_degat:
            print("> Cette attaque n'inflige aucun dégât")

        poison: float = nombre_effet(attaque, "poison")
        if poison > defenseur["poison"]:
            defenseur["poison"] = poison
            if joueur_attaque:
                print("> Vous avez empoisonné l'ennemi :", poison, "dégâts par tour")
            else:
                print("> Vous êtes empoisonné :", poison, "dégâts par tour")

        faiblesse: float = nombre_effet(attaque, "affaiblissement")
        if faiblesse > 0:
            defenseur["affaiblissement"] = faiblesse
            if joueur_attaque:
                print("> Vous avez affaibli l'ennemi de", faiblesse)
            else:
                print("> Vous êtes affaibli de", faiblesse, "pour votre prochaine attaque")

    # ---------- effets sur soi (toujours appliqués) ----------
    soin: float = nombre_effet(attaque, "soin")
    if soin != 0:
        attaquant["vie"] += soin
        if joueur_attaque:
            print("> Vous vous soignez de", soin, "points de vie")
        else:
            print("> L'ennemi se soigne de", soin, "points de vie")

    buff: float = nombre_effet(attaque, "buff")
    if buff != 0:
        attaquant["bonus"] += buff
        if joueur_attaque:
            print("> Vos dégâts augmentent de", buff)
        else:
            print("> Les dégâts de l'ennemi augmentent de", buff)


def combat(gameState: dict, monstre: str) -> bool:
    """Lance un combat contre monstre. Retourne True si le joueur gagne, False sinon."""
    res: bool = False

    # ---------- arme (à mains nues si le joueur n'en a pas) ----------
    arme: dict = {"id": "poings",
                  "atk": {"nom": "coup de poing [dégats : 2]", "dégat": 2},
                  "atkspé": {"nom": "coup de pied [dégats : 3]", "dégat": 3},
                  "atkult": {"nom": "coup de tête [dégats : 5]", "dégat": 5, "max": 1}}
    if "arme" in gameState["inventaire"]:
        arme = gameState["inventaire"]["arme"]
    maxatkult: int = nombre_effet(arme["atkult"], "max")
    compteuratkult: int = 0

    # ---------- force et agilité (perso + armure) ----------
    force: float = gameState["force"]
    agilité: float = gameState["agilité"]
    if "armure" in gameState["inventaire"]:
        force += gameState["inventaire"]["armure"]["force"]
        agilité += gameState["inventaire"]["armure"]["agilité"]

    # ---------- les deux combattants ----------
    # (la vie du monstre est copiée : le monstre sera de nouveau en pleine forme au prochain combat)
    joueur: dict = {"joueur": True, "vie": gameState["vie"], "bonus": force,
                    "poison": 0, "affaiblissement": 0}
    ennemi: dict = {"joueur": False, "vie": gameState["monstres"][monstre]["vie"], "bonus": 0,
                    "poison": 0, "affaiblissement": 0}
    attaques_monstre: list = gameState["monstres"][monstre]["attaque"]

    verbe: str = "attaque"
    if monstre.startswith("les "):
        verbe = "attaquent"

    i: int = 0
    print("\nVous venez d'entrer dans un combat contre", monstre)

    while joueur["vie"] > 0 and ennemi["vie"] > 0:
        attaque_monstre: dict = attaques_monstre[i % len(attaques_monstre)]

        # ---------- menu ----------
        restant: int = maxatkult - compteuratkult
        print("\nQue voulez-vous faire :")
        print("1 -", arme["atk"]["nom"])
        print("2 -", arme["atkspé"]["nom"])
        print("3 -", arme["atkult"]["nom"], "(utilisations restantes :", str(restant) + ")")
        print("4 - esquive")
        choix: str = demander_choix(compteuratkult, maxatkult)
        print("\n\n\n\n\n")

        # ---------- tour du joueur ----------
        esquive_reussie: bool = False
        if choix == "4":
            print("Vous tentez d'esquiver l'attaque ennemie")
            esquive_reussie = random.random() * agilité > 0.7
        else:
            attaque_joueur: dict = arme["atk"]
            if choix == "2":
                attaque_joueur = arme["atkspé"]
            elif choix == "3":
                attaque_joueur = arme["atkult"]
                compteuratkult += 1
            print("Vous effectuez :", attaque_joueur["nom"], "\n")
            lancer_attaque(attaque_joueur, joueur, ennemi, False)
        joueur["affaiblissement"] = 0   # l'affaiblissement ne dure qu'une attaque

        print("-" * 119)

        # ---------- tour du monstre ----------
        if ennemi["vie"] > 0:
            time.sleep(0.5)
            print("\n" + monstre, "vous", verbe, "avec", attaque_monstre["nom"], "\n")
            lancer_attaque(attaque_monstre, ennemi, joueur, esquive_reussie)
            ennemi["affaiblissement"] = 0

        # ---------- poisons (fin du tour) ----------
        if ennemi["vie"] > 0 and joueur["vie"] > 0:
            if ennemi["poison"] > 0:
                ennemi["vie"] -= ennemi["poison"]
                print("\nL'ennemi est empoisonné et perd", ennemi["poison"], "points de vie")
            if joueur["poison"] > 0 and ennemi["vie"] > 0:
                joueur["vie"] -= joueur["poison"]
                print("\nVous êtes empoisonné et perdez", joueur["poison"], "points de vie")

        # ---------- affichage de la vie ----------
        time.sleep(0.5)
        print("=" * 119)
        print("\nIl vous reste désormais", max(joueur["vie"], 0), "points de vie")
        print("vie :\n", barre_de_vie(joueur["vie"]))
        print("\nIl reste désormais", max(ennemi["vie"], 0), "points de vie à l'ennemi")
        print("ennemi :\n", barre_de_vie(ennemi["vie"]))
        print("=" * 119)
        i += 1

    # ---------- fin de combat ----------
    gameState["vie"] = joueur["vie"]
    if joueur["vie"] > 0:
        res = True
        print("Le combat est terminé. BRAVO vous avez vaincu votre adversaire")
    else:
        res = False
        print("Le combat est terminé. Vous avez perdu le combat")
    time.sleep(2)
    return res