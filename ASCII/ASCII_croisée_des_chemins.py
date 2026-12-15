import os


def afficher_carte() -> None:
    # Palette : lettre -> code couleur ANSI 256
    palette: dict = {
        "P": 223,  # parchemin
        "B": 94,   # bordure marron
        "g": 28,   # sol de forêt
        "G": 22,   # feuillage sombre
        "T": 94,   # tronc
        "M": 247,  # montagne (face claire)
        "m": 240,  # montagne (face sombre)
        "W": 255,  # neige
        "F": 70,   # plaine
        "L": 33,   # lac
        "D": 137,  # chemin
        "R": 196,  # marqueur "vous êtes ici"
    }

    largeur: int = 44
    hauteur: int = 28

    # Grille de fond (parchemin)
    grille: list = []
    for y in range(hauteur):
        ligne: list = []
        for x in range(largeur):
            ligne.append("P")
        grille.append(ligne)

    # Liste des rectangles à dessiner, dans l'ordre : (x, y, largeur, hauteur, couleur)
    rectangles: list = []

    # Bordure
    rectangles.append((0, 0, 44, 1, "B"))
    rectangles.append((0, 27, 44, 1, "B"))
    rectangles.append((0, 0, 1, 28, "B"))
    rectangles.append((43, 0, 1, 28, "B"))

    # [1] La forêt : sol
    rectangles.append((3, 3, 11, 11, "g"))

    # Arbres (position du centre du feuillage)
    arbres: list = [(5, 5), (10, 5), (7, 10), (12, 10)]
    for arbre in arbres:
        ax: int = arbre[0]
        ay: int = arbre[1]
        rectangles.append((ax - 1, ay, 3, 3, "G"))   # feuillage
        rectangles.append((ax, ay - 1, 1, 1, "G"))   # pointe
        rectangles.append((ax, ay + 3, 1, 1, "T"))   # tronc

    # [3] La vallée : plaine + lac
    rectangles.append((32, 6, 9, 8, "F"))
    rectangles.append((34, 8, 5, 3, "L"))

    # [2] Les montagnes : (centre x, sommet y, hauteur)
    montagnes: list = [(20, 5, 7), (26, 3, 7)]
    for montagne in montagnes:
        cx: int = montagne[0]
        sommet: int = montagne[1]
        haut: int = montagne[2]
        for i in range(haut):
            my: int = sommet + i
            if i < 2:
                rectangles.append((cx - i, my, 2 * i + 1, 1, "W"))
            else:
                rectangles.append((cx - i, my, i, 1, "M"))
                rectangles.append((cx, my, i + 1, 1, "m"))

    # Chemins
    rectangles.append((7, 14, 2, 6, "D"))
    rectangles.append((7, 19, 16, 2, "D"))
    rectangles.append((22, 12, 2, 12, "D"))
    rectangles.append((36, 14, 2, 6, "D"))
    rectangles.append((23, 19, 14, 2, "D"))

    # Croisée des chemins + marqueur "Vous êtes ici"
    rectangles.append((19, 22, 8, 3, "D"))
    rectangles.append((22, 22, 2, 2, "R"))

    # Dessin des rectangles dans la grille
    for r in rectangles:
        for j in range(r[3]):
            for i in range(r[2]):
                px: int = r[0] + i
                py: int = r[1] + j
                if py >= 0 and py < hauteur and px >= 0 and px < largeur:
                    grille[py][px] = r[4]

    # Affichage
    os.system("")  # active les couleurs ANSI sur Windows
    print()
    print("  CARTE DES TERRES INCONNUES")
    print()

    for ligne in grille:
        texte: str = ""
        derniere: str = ""
        for c in ligne:
            if c != derniere:
                texte = texte + "\033[48;5;" + str(palette[c]) + "m"
                derniere = c
            texte = texte + "  "
        print(texte + "\033[0m")

    # Légende
    print()
    legende: list = [
        ("G", "[1] La forêt (sentier obscur)"),
        ("m", "[2] Les montagnes (chemin périlleux)"),
        ("F", "[3] La vallée (plaines)"),
        ("R", "Vous êtes ici : croisée des chemins"),
    ]
    for element in legende:
        print("\033[48;5;" + str(palette[element[0]]) + "m  \033[0m " + element[1])


# Appel de la fonction
afficher_carte()