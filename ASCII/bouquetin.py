import os
import random
import sys
import time

PALETTE_BOUQUETIN = [
    (16, 18, 22),    # 0 : fond sombre / ombres profondes
    (162, 112, 68),  # 1 : pelage brun chaud / chamois
    (95, 62, 36),    # 2 : cornes annelées / stries sombres
    (228, 214, 192), # 3 : museau clair, barbiche et reflets
]

# Grille 72x40 (nombre pair de lignes pour les paires haut/bas de '▀')
BOUQUETIN = [
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000002222200000000000000000000000000000222220000000000000000000",
    "000000000002222322222000000000000000000000000022222322220000000000000000",
    "000000002222220002222200000000000000000000000022222000222222000000000000",
    "000000222200000000222220000000000000000000000222220000000022220000000000",
    "000022220000000000022222000000000000000000002222200000000000222200000000",
    "000222000000000000002222200000000000000000022222000000000000002220000000",
    "002220000000000000000222220000000000000000222220000000000000000222000000",
    "002200000000000000000022222000000000000002222200000000000000000022000000",
    "002200000000000000000022222220000000000222222200000000000000000022000000",
    "002200000000000000000002222222222222222222222000000000000000000022000000",
    "002220000000000000000000222222222222222222220000000000000000000222000000",
    "000222000000000000000000002221111111111112220000000000000000002220000000",
    "000022220000000000000000001111111111111111110000000000000000222200000000",
    "000002222200000000000000111111111111111111111100000000000222220000000000",
    "000000022222200000000011111111111111111111111111000000222222000000000000",
    "000000000022222222222111111111111111111111111111112222222200000000000000",
    "000000000000000000001111111111111111111111111111111100000000000000000000",
    "000000000000000000001111110001111111111111000111111100000000000000000000",
    "000000000000000000001111110031111111111111300111111100000000000000000000",
    "000000000000000000001111111111111111111111111111111100000000000000000000",
    "000000000000000000000111111111111111111111111111111000000000000000000000",
    "000000000000000000000111111111113333333311111111111000000000000000000000",
    "000000000000000000000011111111333333333333111111110000000000000000000000",
    "000000000000000000000001111113333330033333311111100000000000000000000000",
    "000000000000000000000000111113333330033333311111000000000000000000000000",
    "000000000000000000000000011111333333333333311110000000000000000000000000",
    "000000000000000000000000001111133333333333111100000000000000000000000000",
    "000000000000000000000000000111111111111111111000000000000000000000000000",
    "000000000000000000000000000011111111111111110000000000000000000000000000",
    "000000000000000000000000000001111111111111100000000000000000000000000000",
    "000000000000000000000000000000111111111111000000000000000000000000000000",
    "000000000000000000000000000000001111331100000000000000000000000000000000",
    "000000000000000000000000000000000011330000000000000000000000000000000000",
    "000000000000000000000000000000000000300000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
]

POLICE = {
    "B": ["####.", "#...#", "#...#", "####.", "#...#", "#...#", "####."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "Q": [".###.", "#...#", "#...#", "#...#", "#.#.#", "#..#.", ".##.#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
}

FOND_TEXTE = PALETTE_BOUQUETIN[0]
DEGRADE_TEXTE = [
    PALETTE_BOUQUETIN[3],
    PALETTE_BOUQUETIN[1],
    PALETTE_BOUQUETIN[2],
    (65, 42, 24),
]
COULEUR_BRUIT = (65, 55, 45)
SIGNES = "#@$%&*01"
CARACTERES_LETTRE = "█▓▒#"

VERSION_SIMPLE = """
  ####   ###   #   #   ###   #   #  #####  .###.  #   #
  #   #  #   #  #   #  #   #  #   #  #        #    ##  #
  ####   #   #  #   #  #  ##  #   #  ####     #    # # #
  #   #  #   #  #   #  #   #  #   #  #        #    #  ##
  ####    ###    ###    ###    ###   #####  .###.  #   #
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


def afficher_bouquetin() -> None:
    """Dessine le bouquetin ligne par ligne avec un balayage rapide."""
    largeur = len(BOUQUETIN[0])
    lignes = []
    for y in range(0, len(BOUQUETIN) - 1, 2):
        haut = BOUQUETIN[y]
        bas = BOUQUETIN[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE_BOUQUETIN[int(haut[x])]) + bg(PALETTE_BOUQUETIN[int(bas[x])]) + "▀"
        lignes.append(ligne + RESET)

    for ligne in lignes:
        sys.stdout.write(ligne + "\n")
        sys.stdout.flush()
        time.sleep(0.015)


def ligne_vide(largeur: int) -> list:
    """Retourne une ligne de la grille sans aucune case pleine."""
    return [False] * largeur


def grille_texte(largeur: int) -> list:
    """Retourne la grille des cases pleines (True) de BOUQUETIN, centrée."""
    res = [ligne_vide(largeur)]
    for rang in range(7):
        motif = ""
        for i, lettre in enumerate("BOUQUETIN"):
            if i > 0:
                motif += "."
            motif += POLICE[lettre][rang]
        marge = max(0, (largeur - len(motif)) // 2)
        large = "." * marge + motif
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
    """Fait apparaître BOUQUETIN avec une révélation progressive et un effet de stabilisation."""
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


def ascii_bouquetin() -> None:
    """Affiche l'écran BOUQUETIN complet (ou la version simple sans couleurs)."""
    if couleurs_disponibles():
        sys.stdout.write(HIDE_CURSOR + "\n")
        sys.stdout.flush()
        try:
            afficher_bouquetin()
            afficher_texte(len(BOUQUETIN[0]))
            sys.stdout.write("\n")
            sys.stdout.flush()
            time.sleep(0.6)
        finally:
            sys.stdout.write(SHOW_CURSOR + RESET)
            sys.stdout.flush()
    else:
        print(VERSION_SIMPLE)


if __name__ == "__main__":
    ascii_bouquetin()