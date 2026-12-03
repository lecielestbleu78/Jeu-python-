import os
import random
import sys
import time

PALETTE_ELFE = [
    (10, 24, 22),    # 0 : fond sombre forêt nocturne
    (45, 215, 130),  # 1 : vert émeraude (capuche / tunique)
    (245, 205, 165), # 2 : peau claire / oreilles pointues
    (255, 235, 130), # 3 : cheveux blonds / dorés & détails
]

# Grille 72x36 (nombre pair de lignes pour les paires haut/bas de '▀')
ELFE = [
    "000000000000000000000000000000000111111111111100000000000000000000000000",
    "000000000000000000000000000000011111111111111110000000000000000000000000",
    "000000000000000000000000000001111111111111111111100000000000000000000000",
    "000000000000000000000000000111111111111111111111110000000000000000000000",
    "000000000000000000000000001111111111111111111111111000000000000000000000",
    "000000000000000000000000011111111111111111111111111100000000000000000000",
    "000000000000000000000000111111111111111111111111111110000000000000000000",
    "000000000000000000000001111111111111111111111111111111000000000000000000",
    "000000000000000000000011111111111111111111111111111111100000000000000000",
    "000000000000000000000111111111111111111111111111111111110000000000000000",
    "000000000000000000001111111111111111111111111111111111111000000000000000",
    "000000000000000000001111111111111111111111111111111111111000000000000000",
    "000000000000000000011111111111111111111111111111111111111100000000000000",
    "000000000000000000011113333333333333333333333333333331111100000000000000",
    "000000000000000000011133333333333333333333333333333333111100000000000000",
    "2222222220000000000113333322222222222222222222222233333311000000000222222222",
    "0022222222200000000133332222222222222222222222222222333310000000022222222200",
    "0000222222222000000133222222222222222222222222222222223310000002222222220000",
    "0000002222222220000132222222002222222222222200222222222310000222222222000000",
    "0000000022222222200122222222002222222222222200222222222210022222222200000000",
    "0000000000222222222222222222222222222222222222222222222222222222220000000000",
    "0000000000002222222222222222222222222222222222222222222222222222000000000000",
    "0000000000000022222222222222222222222222222222222222222222222200000000000000",
    "0000000000000000222222222222222222222222222222222222222222220000000000000000",
    "0000000000000000002222222222222222222222222222222222222222000000000000000000",
    "0000000000000000000022222222222222222222222222222222222200000000000000000000",
    "0000000000000000000000222222222222222222222222222222220000000000000000000000",
    "0000000000000000000000002222222222222222222222222222000000000000000000000000",
    "0000000000000000000000000022222222222222222222222200000000000000000000000000",
    "0000000000000000000000000000111111111111111111110000000000000000000000000000",
    "0000000000000000000000000111111111113333331111111110000000000000000000000000",
    "0000000000000000000000111111111111133333331111111111100000000000000000000000",
    "0000000000000000000011111111111111113333311111111111110000000000000000000000",
    "0000000000000000001111111111111111111111111111111111111000000000000000000000",
    "0000000000000000111111111111111111111111111111111111111110000000000000000000",
    "0000000000000011111111111111111111111111111111111111111111100000000000000000",
]

POLICE = {
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "F": ["#####", "#....", "#....", "####.", "#....", "#....", "#...."],
}

FOND_TEXTE = PALETTE_ELFE[0]
DEGRADE_TEXTE = [
    PALETTE_ELFE[3],
    PALETTE_ELFE[1],
    (25, 150, 105),
    (15, 95, 75),
]
COULEUR_BRUIT = (25, 85, 65)
SIGNES = "#@$%&*01"
CARACTERES_LETTRE = "█▓▒#"

VERSION_SIMPLE = """
  #####  #      #####  #####
  #      #      #      #
  ####   #      ####   ####
  #      #      #      #
  #####  #####  #      #####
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


def afficher_elfe() -> None:
    """Dessine l'elfe ligne par ligne avec un balayage rapide."""
    largeur = len(ELFE[0])
    lignes = []
    for y in range(0, len(ELFE) - 1, 2):
        haut = ELFE[y]
        bas = ELFE[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE_ELFE[int(haut[x])]) + bg(PALETTE_ELFE[int(bas[x])]) + "▀"
        lignes.append(ligne + RESET)

    for ligne in lignes:
        sys.stdout.write(ligne + "\n")
        sys.stdout.flush()
        time.sleep(0.015)


def ligne_vide(largeur: int) -> list:
    """Retourne une ligne de la grille sans aucune case pleine."""
    return [False] * largeur


def grille_texte(largeur: int) -> list:
    """Retourne la grille des cases pleines (True) de ELFE, centrée."""
    res = [ligne_vide(largeur)]
    for rang in range(7):
        motif = ""
        for i, lettre in enumerate("ELFE"):
            if i > 0:
                motif += "."
            motif += POLICE[lettre][rang]
        large = "".join(c * 3 for c in motif)
        marge = max(0, (largeur - len(large)) // 2)
        large = "." * marge + large
        ligne = [x < len(large) and large[x] == "#" for x in range(largeur)]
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
    """Fait apparaître ELFE avec une révélation progressive et un effet de stabilisation."""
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


def ascii_elfe() -> None:
    """Affiche l'écran ELFE complet (ou la version simple sans couleurs)."""
    if couleurs_disponibles():
        sys.stdout.write(HIDE_CURSOR + "\n")
        sys.stdout.flush()
        try:
            afficher_elfe()
            afficher_texte(len(ELFE[0]))
            sys.stdout.write("\n")
            sys.stdout.flush()
            time.sleep(0.6)
        finally:
            sys.stdout.write(SHOW_CURSOR + RESET)
            sys.stdout.flush()
    else:
        print(VERSION_SIMPLE)

