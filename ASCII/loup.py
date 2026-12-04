import os
import random
import sys
import time

PALETTE_LOUP_LUNES = [
    (10, 12, 20),     # 0 : fond sombre
    (38, 42, 52),     # 1 : fourrure noire / anthracite duveteuse
    (118, 128, 148),  # 2 : museau gris-bleu clair, intérieur d'oreilles et marques frontales
    (225, 232, 245),  # 3 : reflets blancs brillants dans les yeux et fines marques
]

# Grille 72x40 (nombre pair de lignes pour les paires haut/bas de '▀')
LOUP_LUNES = [
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000111000000000000000000000000001110000000000000000000000",
    "000000000000000011221100000000000000000000000112211000000000000000000000",
    "000000000000000112221110000000000000000000011122211000000000000000000000",
    "000000000000001122221111111111111111111111111122221100000000000000000000",
    "000000000000001122111111111111111311111111111111221100000000000000000000",
    "000000000000011111111111111111222222111111111111111110000000000000000000",
    "000000000000011111111111111111223222111111111111111110000000000000000000",
    "000000000000111111111111111111122211111111111111111111000000000000000000",
    "000000000001111111111111111111111111111111111111111111100000000000000000",
    "000000000011111111111111111111111111111111111111111111110000000000000000",
    "000000000111111111111111111111111111111111111111111111111000000000000000",
    "000000000111111111111100000011111111111100000011111111111000000000000000",
    "000000000111111111110003000011111111111100030000111111111000000000000000",
    "000000000111111111110000000011111111111100000000111111111000000000000000",
    "000000000011111111111111111111222222111111111111111111110000000000000000",
    "000000000011111111111111111122222222221111111111111111100000000000000000",
    "000000000001111111111111111222220000222211111111111111000000000000000000",
    "000000000001111111111111111122222222221111111111111111000000000000000000",
    "000000000000111111111111111111222222111111111111111110000000000000000000",
    "000000000000011111111111111111111111111111111111111100000000000000000000",
    "000000000000001111111111111111111111111111111111111000000000000000000000",
    "000000000000000011111111111111111111111111111111100000000000000000000000",
    "000000000000000000111111111111111111111111111111000000000000000000000000",
    "000000000000000000001111111111111111111111111100000000000000000000000000",
    "000000000000000000000011111111111111111111110000000000000000000000000000",
    "000000000000000000000001111111111111111111000000000000000000000000000000",
    "000000000000000000000000111111111111111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000011111110001111110000000000000000000000000000000",
    "000000000000000000000000001111100000111110000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
]

POLICE = {
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "S": [".###.", "#...#", "#....", ".###.", "....#", "#...#", ".###."],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
}

TITRE = "LOUP DES LUNES"

FOND_TEXTE = PALETTE_LOUP_LUNES[0]
DEGRADE_TEXTE = [
    PALETTE_LOUP_LUNES[3],
    PALETTE_LOUP_LUNES[2],
    (85, 96, 118),
    (52, 60, 76),
]
COULEUR_BRUIT = (45, 52, 68)
SIGNES = "#@$%&*01"
CARACTERES_LETTRE = "█▓▒#"

VERSION_SIMPLE = """
  #      ###   #   #  ####    ####   #####   ###     #      #   #  #   #  #   #  #####   ###
  #     #   #  #   #  #   #   #   #  #      #        #      #   #  ##  #  #   #  #      #
  #     #   #  #   #  ####    #   #  ####    ###     #      #   #  # # #  #####  ####    ###
  #     #   #  #   #  #       #   #  #          #    #      #   #  #  ##  #   #  #          #
  #####  ###    ###   #       ####   #####   ###     #####   ###   #   #  #   #  #####   ###
"""

RESET = "\033[0m"
HIDE_CURSOR = "\033[?25l"
SHOW_CURSOR = "\033[?25h"


def rgb_vers_256(c: tuple) -> int:
    """Convertit un triplet (R, V, B) vers l'indice le plus proche de la palette ANSI 256."""
    r, g, b = c
    if r == g == b:
        if r < 8:
            return 16
        if r > 248:
            return 231
        return round((r - 8) / 247 * 24) + 232
    ri = round(r / 255 * 5)
    gi = round(g / 255 * 5)
    bi = round(b / 255 * 5)
    return 16 + 36 * ri + 6 * gi + bi


def couleurs_disponibles() -> bool:
    """True si le terminal sait afficher les couleurs ANSI."""
    res = False
    if not os.environ.get("NO_COLOR") and sys.stdout.isatty():
        if os.name == "nt":
            os.system("")
        res = True
    return res


def fg(c: tuple) -> str:
    """Code ANSI 256 couleurs pour le texte."""
    return f"\033[38;5;{rgb_vers_256(c)}m"


def bg(c: tuple) -> str:
    """Code ANSI 256 couleurs pour le fond."""
    return f"\033[48;5;{rgb_vers_256(c)}m"


def afficher_loup_lunes() -> None:
    """Dessine le bébé loup des lunes ligne par ligne avec un balayage rapide."""
    largeur = len(LOUP_LUNES[0])
    lignes = []
    for y in range(0, len(LOUP_LUNES) - 1, 2):
        haut = LOUP_LUNES[y]
        bas = LOUP_LUNES[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE_LOUP_LUNES[int(haut[x])]) + bg(PALETTE_LOUP_LUNES[int(bas[x])]) + "▀"
        lignes.append(ligne + RESET)

    for ligne in lignes:
        sys.stdout.write(ligne + "\n")
        sys.stdout.flush()
        time.sleep(0.015)


def ligne_vide(largeur: int) -> list:
    """Retourne une ligne de la grille sans aucune case pleine."""
    return [False] * largeur


def grille_texte(largeur: int) -> list:
    """Retourne la grille des cases pleines (True) de LOUP DES LUNES, centrée et sans coupure."""
    res = [ligne_vide(largeur)]
    for rang in range(7):
        motif = ""
        for i, lettre in enumerate(TITRE):
            if i > 0:
                motif += ".." if lettre == " " or TITRE[i - 1] == " " else "."
            if lettre != " ":
                motif += POLICE[lettre][rang]
        # 14 caractères/espaces de 6 colonnes max : on garde `motif` tel quel pour tenir dans 72 colonnes
        marge = max(0, (largeur - len(motif)) // 2)
        ligne_str = "." * marge + motif
        ligne = [x < len(ligne_str) and ligne_str[x] == "#" for x in range(largeur)]
        res.append(ligne)
    res.append(ligne_vide(largeur))
    return res


def image_texte(grille: list, signes: list, seuils: list, progression: float) -> list:
    """Construit une image du texte ; progression va de 0 (bruit) à 1 (révélé)."""
    res = []
    nb_couleurs = len(DEGRADE_TEXTE)
    hauteur = len(grille)
    largeur = len(grille[0]) if hauteur > 0 else 0
    densite_bruit = max(0.0, 1.0 - progression * 1.45)

    for y in range(hauteur):
        couleur = DEGRADE_TEXTE[min(y * nb_couleurs // max(1, hauteur), nb_couleurs - 1)]
        ligne = bg(FOND_TEXTE)
        for x in range(largeur):
            plein = grille[y][x]
            seuil_onde = (
                seuils[y][x] * 0.65
                + (x / max(1, largeur)) * 0.25
                + (y / max(1, hauteur)) * 0.10
            )
            if plein and seuil_onde <= progression:
                if progression < 0.999 and random.random() < (1.0 - progression) * 0.25:
                    ligne += fg(couleur) + random.choice(CARACTERES_LETTRE)
                else:
                    ligne += fg(couleur) + signes[y][x]
            elif plein or random.random() < densite_bruit * 0.28:
                ligne += fg(COULEUR_BRUIT) + random.choice(SIGNES)
            else:
                ligne += " "
        res.append(ligne + RESET)
    return res


def afficher_texte(largeur: int) -> None:
    """Fait apparaître LOUP DES LUNES avec une révélation progressive et un effet de stabilisation."""
    grille = grille_texte(largeur)
    signes = []
    seuils = []
    for y in range(len(grille)):
        ligne_signes = []
        ligne_seuils = []
        for x in range(len(grille[y])):
            ligne_signes.append(random.choice(CARACTERES_LETTRE))
            ligne_seuils.append(random.random())
        signes.append(ligne_signes)
        seuils.append(ligne_seuils)

    etapes = 28
    for etape in range(etapes + 1):
        progression = etape / etapes
        lignes = image_texte(grille, signes, seuils, progression)
        if etape > 0:
            sys.stdout.write(f"\033[{len(lignes)}A")
        sys.stdout.write("\n".join(lignes) + "\n")
        sys.stdout.flush()
        time.sleep(0.045)


def ascii_loup_lunes() -> None:
    """Affiche l'écran LOUP DES LUNES complet (ou la version simple sans couleurs)."""
    if couleurs_disponibles():
        sys.stdout.write(HIDE_CURSOR + "\n")
        sys.stdout.flush()
        try:
            afficher_loup_lunes()
            afficher_texte(len(LOUP_LUNES[0]))
            sys.stdout.write("\n")
            sys.stdout.flush()
            time.sleep(0.6)
        finally:
            sys.stdout.write(SHOW_CURSOR + RESET)
            sys.stdout.flush()
    else:
        print(VERSION_SIMPLE)

