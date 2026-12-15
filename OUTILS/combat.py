"""
Fonctions annexes pour les combats.

Ces fonctions ne décident JAMAIS de la page suivante : elles retournent
une information (ici True / False) et c'est la page qui choisit la suite.

Pour les utiliser dans une page :
    from OUTILS.combat import combat_dragon
"""


#LES MONSTRES COMME LE JOUEUR PEUVENT
#se soigner avec ["soin"] = x
#s'augmenter leurs dégats avec ["buff"] = x
#empoisonner l'adversaire avec ["poison"] = x
#baisser les dégats de leurs adversaires avec ["affaiblissement"] = x
#soigner l'adversaire avec des dégats négatifs



import random
import time
def combat(gameState: dict, monstre: str) -> bool:
    
    #pose des variables
    numéroattaque : int = None
    i: int=0
    compteuratkult:int=0
    print("\nVous venez d'entrer dans un combat contre" , monstre)
    atk1 :str = str(gameState["inventaire"]["arme"]["atk"]["nom"])
    atk2 :str= str(gameState["inventaire"]["arme"]["atkspé"]["nom"])
    atk3 :str=str(gameState["inventaire"]["arme"]["atkult"]["nom"])
    atk1dégat:float=gameState["inventaire"]["arme"]["atk"]["dégat"]
    atk2dégat:float=gameState["inventaire"]["arme"]["atkspé"]["dégat"]
    atk3dégat:float=gameState["inventaire"]["arme"]["atkult"]["dégat"]
    maxatkult: int= gameState["inventaire"]["arme"]["atkult"]["max"]
    
    
    
    #forcearmure 
    if "armure" in gameState["inventaire"]:
        forcearmure = gameState["inventaire"]["armure"]["force"]+gameState["force"]
    else :
        forcearmure = gameState["force"]
    
        
    #agilité = agilité de l'armure + agilité du perso  
    if "armure" in gameState["inventaire"]:
        agilité = gameState["inventaire"]["armure"]["agilité"] + gameState["agilité"]
    else :
        agilité = gameState["agilité"]
        
    
    poisonjoueur : float= 0 #poison infligé au joueur par le monstre
    poisonmonstre: float=0 #poison infligé au monstre par le joueur
    message :str = ("Que voulez-vous faire:   \n1 - "+atk1+"\n2 - "+atk2+"\n3 - "+atk3+"\n4- esquive")
    
    
    
    
    
    while gameState["vie"] > 0 and gameState["monstres"][monstre]["vie"] > 0 :
        
        #attaque des monstres et variables
        atkmonstre=gameState["monstres"][monstre]["attaque"][i%len(gameState["monstres"][monstre]["attaque"])]["nom"]
        atkmonstredégat=gameState["monstres"][monstre]["attaque"][i%len(gameState["monstres"][monstre]["attaque"])]["dégat"]
        affaiblissementjoueur : float = 0
        affaiblissementmonstre : float = 0
        esquive :float = 0
        
        #POISONMONSTRE
        if "poison" in gameState["monstres"][monstre]["attaque"][i%len(gameState["monstres"][monstre]["attaque"])]:
            poisonjoueur= gameState["monstres"][monstre]["attaque"][i%len(gameState["monstres"][monstre]["attaque"])]["poison"]
            
            
        print(message)
        choix : str = input(">")
        print("\n\n\n\n\n")
        
        #résolution tour joueur
        
        
        
            #résolution affaiblissement infligé au joueur par le monstre
        if affaiblissementjoueur != 0:
            atk1dégat -= affaiblissementjoueur
            atk2dégat -= affaiblissementjoueur
            atk3dégat -= affaiblissementjoueur
            print("\nVous êtes affaibli de", affaiblissementjoueur)
            
            
  
            #résolution choix d'attaque
        if choix == "1":
            print("\nVous effectuez :" , atk1,"\n\n> Cela inflige" , atk1dégat, "dégats à l'ennemi")
            gameState["monstres"][monstre]["vie"] -= atk1dégat + forcearmure
            
        elif choix == "2":
            print("\nVous effectuez" , atk2,"\n\n> Cela inflige" , atk2dégat, "dégats à l'ennemi")
            gameState["monstres"][monstre]["vie"] -= (atk2dégat + forcearmure)
            
        elif choix == "3":
            if compteuratkult < maxatkult:
                print("\nVous effectuez" , atk3 ,"\n\n> Cela inflige" , atk3dégat, "dégats à l'ennemi")
                gameState["monstres"][monstre]["vie"] -= atk3dégat + forcearmure
                compteuratkult += 1
                print("vous pouvez encore utiliser cette attaque", maxatkult-compteuratkult, "fois")
            else :
                print("Cette attaque n'est plus disponible")
                combat(gameState, monstre)
                
        elif choix == "4":
            esquive = random.random() * agilité
            print("vous tentez d'esquiver l'attaque ennemie")
            
        else :
            combat(gameState, monstre)
            
        if choix == "1":
            numéroattaque = "atk"
        elif choix == "2":
            numéroattaque = "atkspé"
        elif choix == "3" :
            numéroattaque = "atkult"
        
            
            
            
        if choix != "4" :
            
                #résolution poison infligé au monstre par le joueur
            if "poison" in gameState["inventaire"]["arme"][numéroattaque]:
                poisonmonstre = gameState["inventaire"]["arme"][numéroattaque]["poison"]
                print("> Vous avez empoisonné le monstre de", poisonmonstre)
            
                #résolution affaiblissement infligé au monstre par le joueur
            if "affaiblissement" in gameState["inventaire"]["arme"][numéroattaque]:
                affaiblissementmonstre = gameState["inventaire"]["arme"][numéroattaque]["affaiblissement"]
                print("> Vous avez affaibli le monstre de", affaiblissementmonstre)
            
                #résolution soin du joueur à lui-même
            if "soin" in gameState["inventaire"]["arme"][numéroattaque]:
                gameState["vie"] += gameState["inventaire"]["arme"][numéroattaque]["soin"]
                print("> Vous vous soignez de", gameState["inventaire"]["arme"][numéroattaque]["soin"] , "points de vie")
                
                #résolution buff dégat du joueur à lui-même
            if "buff" in gameState["inventaire"]["arme"][numéroattaque]:
                forcearmure += gameState["inventaire"]["arme"][numéroattaque]["buff"]
                print("> Vos dégats augmentent de", gameState["inventaire"]["arme"][numéroattaque]["buff"])
        
            #résolution poison infligé au joueur par le monstre
        if poisonjoueur !=0:
            gameState["vie"] -= poisonjoueur
            print("\nvous êtes empoisonné et perdez" , poisonjoueur,"points de vie")
            
            
            
            
            
        
        
        
        print("-----------------------------------------------------------------------------------------------------------------------")
        
        
        
        
        
        
        #résolution tour monstre
        if gameState["monstres"][monstre]["vie"]>0:
        
                #résolution affaiblissement infligé au joueur par le monstre
            time.sleep(0.5)       
                
            print("\n"+ monstre, "vous attaque avec", atkmonstre)
            
            if esquive > 0.7 :
                print("Vous esquivez avec succès l'attaque ennemie")
                
            elif esquive > 0:
                if atkmonstredégat < 0:
                    if affaiblissementmonstre <= atkmonstredégat :
                        print("Votre esquive a échouée, cela vous soigne de" , -(atkmonstredégat - affaiblissementmonstre), "points de vie")
                        gameState["vie"] -= atkmonstredégat - affaiblissementmonstre
                    else :
                        print("Le monstre était trop affaibli pour faire quoi que ce soit")
                elif atkmonstredégat >0:
                    if affaiblissementmonstre <= atkmonstredégat :
                        print("Votre esquive échoue, cela vous inflige", atkmonstredégat -affaiblissementmonstre, "dégats")
                        gameState["vie"] -= atkmonstredégat- affaiblissementmonstre
                    else :
                        print("Le monstre était trop affaibli pour faire quoi que ce soit")
                    
            elif esquive == 0:
                if atkmonstredégat < 0:
                    if affaiblissementmonstre <= atkmonstredégat :
                        print("Cela vous soigne de" , -(atkmonstredégat - affaiblissementmonstre), "points de vie")
                        gameState["vie"] -= atkmonstredégat- affaiblissementmonstre
                    else :
                        print("Le monstre était trop affaibli pour faire quoi que ce soit")
                elif atkmonstredégat >0:
                    if affaiblissementmonstre <= atkmonstredégat :
                        print("Cela vous inflige", atkmonstredégat - affaiblissementmonstre, "dégats")
                        gameState["vie"] -= atkmonstredégat- affaiblissementmonstre
                    else:
                        print("Le monstre était trop affaibli pour faire quoi que ce soit")
                elif atkmonstredégat == 0:
                    print("L'attaque de l'adversaire ne  vous a fait aucun dégat")
             
            else :
                print("ERREUR ATKMONSTREDEGAT")
                
                
                #résolution poison infligé au monstre par le joueur
            if poisonmonstre !=0:
                gameState["monstres"][monstre]["vie"] -= poisonmonstre
                print("\nLe monstre est empoisonné et perd" , poisonmonstre,"points de vie")
        
            
            
          
            
            
            
        #affichage vie
        time.sleep(0.5)
        print("=======================================================================================================================")
        print("\nil vous reste désormais", gameState["vie"], "points de vie")
        print("vie :\n", "|"*((int(gameState["vie"]/10)+1)))
        print("\nil reste désormais", gameState["monstres"][monstre]["vie"], "points de vie à l'ennemi")
        print("ennemi :\n", "|"*((int(gameState["monstres"][monstre]["vie"]/10))+1))
        print("=======================================================================================================================")
        i +=1
        
    #fin de combat
    if gameState["vie"] > 0:
        res = True
        print("Le combat est terminé. BRAVO vous avez vaincu votre adversaire")
    elif gameState["vie"] <= 0:
        res= False
        print("Le combat est terminé. Vous avez perdu le combat")
    else :
        print("ERREUR COMBAT")
    time.sleep(2)
    return res
    
        