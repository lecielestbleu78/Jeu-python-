import os
import random
import sys
import time

PALETTE_TIGRE = [
    (18, 16, 15),    # 0 : rayures noires / pupilles / contours / fond sombre
    (235, 125, 30),  # 1 : pelage orange vif du tigre du Bengale
    (250, 242, 224), # 2 : museau blanc, bajoues, sourcils et intérieur d'oreille
    (245, 200, 55),  # 3 : yeux jaunes dorés / reflets chauds
]

# Grille 72x40 (nombre pair de lignes pour les paires haut/bas de '▀')
TIGRE = [
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000111111000000000000000000000000111111000000000000000000",
    "000000000000000111122211110000000000000000000011112221111000000000000000",
    "000000000000001112222221111000000000000000001111222222111100000000000000",
    "000000000000001112222221111111111111111111111111222222111100000000000000",
    "000000000000001111222111111111111111111111111111122211111100000000000000",
    "000000000000000111111111110011111110011111110011111111111000000000000000",
    "000000000000000011111111110001111110011111100011111111110000000000000000",
    "000000000000000011111111111001111110011111100111111111110000000000000000",
    "000000000000000111111111111111111111111111111111111111111000000000000000",
    "000000000000001111111111111111111111111111111111111111111100000000000000",
    "000000000000001111111111111111111111111111111111111111111100000000000000",
    "000000000000001111111111111111111111111111111111111111111100000000000000",
    "000000000000011111111122222222111111111111222222221111111110000000000000",
    "000000000000011111111223333022111111111111220333322111111110000000000000",
    "000000000000011111111223303322111111111111223303322111111110000000000000",
    "000000000000011111111122222222111111111111222222221111111110000000000000",
    "000000000000001111111111111111111111111111111111111111111100000000000000",
    "000000000000001111110011111111111111111111111111110011111100000000000000",
    "000000000000001111110011111111122222222222111111110011111100000000000000",
    "000000000000001111111001111112222222222222221111110011111100000000000000",
    "000000000000001111111111111122222222222222222211111111111100000000000000",
    "000000000000000111111111111122222200000022222211111111111000000000000000",
    "000000000000000111111111111122222220000222222211111111111000000000000000",
    "000000000000000011111111111122222222002222222211111111110000000000000000",
    "000000000000000011111111111122222222222222222211111111110000000000000000",
    "000000000000000011111111111122222220000222222211111111110000000000000000",
    "000000000000000011111111111100222222222222220011111111110000000000000000",
    "000000000000000001111111111100002222222222000011111111100000000000000000",
    "000000000000000001111111111111112222222222111111111111100000000000000000",
    "000000000000000000111111111111111111111111111111111111000000000000000000",
    "000000000000000000011111111111111111111111111111111110000000000000000000",
    "000000000000000000001111111111111111111111111111111100000000000000000000",
    "000000000000000000000111111111111111111111111111111000000000000000000000",
    "000000000000000000000001111111111111111111111111110000000000000000000000",
    "000000000000000000000000001111111111111111111111000000000000000000000000",
    "000000000000000000000000000001111111111111111100000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
    "000000000000000000000000000000000000000000000000000000000000000000000000",
]

POLICE = {
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "I": [".###.", "..#..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
}

FOND_TEXTE = PALETTE_TIGRE[0]
DEGRADE_TEXTE = [
    PALETTE_TIGRE[2],
    PALETTE_TIGRE[3],
    PALETTE_TIGRE[1],
    (175, 70, 15),
]
COULEUR_BRUIT = (95, 55, 20)
SIGNES = "#@$%&*01"
CARACTERES_LETTRE = "█▓▒#"

VERSION_SIMPLE = """
  #####  .###.   ####   ####   #####
    #      #    #       #   #  #
    #      #    #  ###  ####   ####
    #      #    #    #  #  #   #
    #    .###.   ####   #   #  #####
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


def afficher_tigre() -> None:
    """Dessine le tigre ligne par ligne avec un balayage rapide."""
    largeur = len(TIGRE[0])
    lignes = []
    for y in range(0, len(TIGRE) - 1, 2):
        haut = TIGRE[y]
        bas = TIGRE[y + 1]
        ligne = ""
        for x in range(largeur):
            ligne += fg(PALETTE_TIGRE[int(haut[x])]) + bg(PALETTE_TIGRE[int(bas[x])]) + "▀"
        lignes.append(ligne + RESET)

    for ligne in lignes:
        sys.stdout.write(ligne + "\n")
        sys.stdout.flush()
        time.sleep(0.015)


def ligne_vide(largeur: int) -> list:
    """Retourne une ligne de la grille sans aucune case pleine."""
    return [False] * largeur


def grille_texte(largeur: int) -> list:
    """Retourne la grille des cases pleines (True) de TIGRE, centrée."""
    res = [ligne_vide(largeur)]
    for rang in range(7):
        motif = ""
        for i, lettre in enumerate("TIGRE"):
            if i > 0:
                motif += "."
            motif += POLICE[lettre][rang]
        large = "".join(c * 2 for c in motif)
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
    """Fait apparaître TIGRE avec une révélation progressive et un effet de stabilisation."""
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


def ascii_tigre() -> None:
    """Affiche l'écran TIGRE complet (ou la version simple sans couleurs)."""
    if couleurs_disponibles():
        sys.stdout.write(HIDE_CURSOR + "\n")
        sys.stdout.flush()
        try:
            afficher_tigre()
            afficher_texte(len(TIGRE[0]))
            sys.stdout.write("\n")
            sys.stdout.flush()
            time.sleep(0.6)
        finally:
            sys.stdout.write(SHOW_CURSOR + RESET)
            sys.stdout.flush()
    else:
        print(VERSION_SIMPLE)
