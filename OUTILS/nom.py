import time
def demander_nom() -> str:
    """Demande le nom du joueur et en attribue un autre au hasard s'il est interdit."""
    nom: str = input("Quel est votre nom ? ").strip()

    nom_interdit: set[str] = {
# Allemagne / Italie / Espagne
        "hitler", "adolf", "adolf hitler", "führer", "fuhrer",
        "mussolini", "benito mussolini", "duce",
        "franco", "francisco franco",

        # Union soviétique / Russie
        "staline", "stalin", "joseph staline", "joseph stalin",
        "poutine", "putin", "vladimir poutine", "vladimir putin",
        "lenine", "lenin", "vladimir lenine", "vladimir lenin",
        "beria",

        # Chine / Asie de l'Est
        "mao", "mao zedong", "mao tse-toung", "mao tsé-toung",
        "kim jong-un", "kim jong un", "kim jongun",
        "kim jong-il", "kim jong il",
        "kim il-sung", "kim il sung",

        # Cambodge / Asie du Sud-Est
        "pol pot", "saloth sar",

        # Amérique latine
        "pinochet", "augusto pinochet",
        "castro", "fidel castro", "fidel",
        "che guevara", "guevara", "che",

        # Moyen-Orient / Afrique du Nord
        "saddam", "saddam hussein", "hussein",
        "kadhafi", "gaddafi", "mouammar kadhafi", "mouammar gaddafi",
        "assad", "bachar", "bachar el-assad", "bachar al-assad", "hafez el-assad",
        "ben laden", "bin laden", "osama", "oussama", "osama bin laden", "oussama ben laden",
        "baghdadi", "al-baghdadi", "abou bakr al-baghdadi",

        # Afrique
        "idi amin", "amin dada", "idi amin dada",
        "bokassa", "jean-bedel bokassa",
        "mengistu",

        # Balkans / Europe de l'Est
        "milosevic", "slobodan milosevic", "slobodan",
        "ceausescu", "nicolae ceausescu",
        "hoxha", "enver hoxha",

        # Autres
        "pol pot",
        "tojo", "hideki tojo",
        "videla", "jorge videla",
        "stroessner", "alfredo stroessner",
    }

    nom_altern : str = "player 1"
    if nom.lower() in nom_interdit:
        nom : str = nom_altern
        print(f"\nNom non autorisé. Nouveau nom attribué : {nom_altern}")
    time.sleep(2)
    return nom