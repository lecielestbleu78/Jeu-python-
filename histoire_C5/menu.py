# python3 moteur.py histoire_A12 dans TP_heros dans le powershell
#cd C:\Users\lucas\OneDrive\
import time
from ASCII.intro import livre_dont_vous_etes_le_heros
from OUTILS.nom import demander_nom
def menu() -> dict:
    """Création du personnage : retourne le dictionnaire gameState."""
    print("=== CRÉATION DU PERSONNAGE ===")
    nom: str = demander_nom()
    gameState: dict = {
        "nom": nom,
        "force": 1,
        "agilité": 1,
        "chance": 0,
        "vie": 100,
        "inventaire": {},
        "familier": {},
        "maladie": {},
        "secret" : 0,
        "coffre1" : 1,
        "monstres" : {"les orcs" :{"vie" : 120,
                              "attaque" :
                                        [{"nom" : "coup de boule",
                                          "dégat" : 10,
                                          "type" : "atk"},
                                         
                                        {"nom" : "charge" ,
                                         "dégat" : 9,
                                         "type" : "atk",
                                         "affaiblissement" : True},
                                         
                                         {"nom" : "jet de pierre" ,
                                         "dégat" : 6,
                                         "type" : "atk spé"}]},
                      
                      "les elfes" : {"vie" : 90,
                              "attaque" :
                                        [{"nom" : "flèche en oreille d'orc",
                                          "dégat" : 10,
                                          "type" : "atk"},
                                         
                                        {"nom" : "flèche en or" ,
                                         "dégat" : 5,
                                         "type" : "atk spé",
                                         "affaiblissement": 5},
                                         
                                        {"nom" : "flèche enflammée",
                                         "dégat" : 10,
                                         "type" : "atk spé",
                                         "poison" : 3}]},
                      
                      "le bouquetin" :{"vie" : 35,
                              "attaque" :
                                        [{"nom" : "charge",
                                          "dégat" : 8,
                                          "type" : "atk"},
                                         
                                        {"nom" : "coup de corne" ,
                                         "dégat" : 5,
                                         "type" : "atk"}]},
                      
                      "le dragon" :{"vie" : 900,
                              "attaque" :
                                        [{"nom" : "coup de patte",
                                          "dégat" : 20,
                                          "type" : "atk"},
                                         
                                        {"nom" : "souffle de feu" ,
                                         "dégat" : 40,
                                         "type" : "atk spé",
                                         "poison" : 4},
                                         
                                         {"nom" : "boule de feu" ,
                                         "dégat" : 28,
                                         "type" : "atk spé",
                                          "poison" : 4},
                                         
                                         {"nom" : "coup d'aile" ,
                                         "dégat" : 20,
                                         "type" : "atk"}]},
                      
                      "le rat" :{"vie" : 20,
                              "attaque" :
                                        [{"nom" : "griffure",
                                          "dégat" : 2,
                                          "type" : "atk"},
                                         
                                        {"nom" : "crachat" ,
                                         "dégat" : 1,
                                         "type" : "atk spé"},
                                         
                                         {"nom" : "morsure",
                                          "dégat" : -10 ,
                                          "type" : "atk spé",
                                          "poison" : 3}]},
                      
                      "le squelette" :{"vie": 70,
                                       "attaque" :
                                       [{"nom" : "flèche osseuse",
                                         "dégat" : 7,
                                         "type" : "atk spé"},
                                        
                                        {"nom" : "coup d'os",
                                         "dégat" : 10,
                                         "type" : "atk",
                                         "affaiblissement" : 2},
                                        
                                        {"nom" : "col du fémur",
                                         "dégat" : 6,
                                         "affaiblissement" : 9}]},
        
                        "les gobelins" : {"vie" : 100,
                                          "attaque" :
                                          [{"nom" : "attaque de gobelin numéro 1",
                                            "dégat" : 8},
                                           
                                           {"nom" : "attaque de gobelin numéro 2",
                                            "dégat" : 10},
                                           
                                           {"nom" : "attaque de gobelin numéro 3",
                                            "dégat" : 7},
                                           
                                           {"nom" : "attaque de gobelin numéro 4",
                                            "dégat" : 9},
                                           
                                           {"nom" : "attaque de gobelin numéro 5",
                                            "dégat" : 4}]},
        
                        "le tigre" : { "vie" : 70,
                                       "attaque" :
                                       [{"nom" : "griffure de tigre" , "dégat" : 7},
                                        
                                        {"nom" : "morsure", "dégat" : 14}]}}}
                                            
    
    livre_dont_vous_etes_le_heros()
    print(f"Bienvenue, {nom} ! Force : {gameState['force']}, Vie : {gameState['vie']}, Chance : {gameState['chance']}, Agilité : {gameState['agilité']}\n")

    return gameState
