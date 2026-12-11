import random
def mastermind(tentative):
    
    
    
    #Pose des variables
    liste  : list = [0,1,2,3,4,5,6,7,8,9]
    code : list = []
    bienplacé : int = 0
    danslecode : int = 0
    
    
    
    #Création du code à trouver
    for i in range(4) :
        chiffre : int =random.randint(0,9)
        while chiffre in code :
            chiffre : int =random.randint(0,9)
        code.append(chiffre)
    étapetentative:int=0
    
    
    #tentative de trouver le code
    for i in range(tentative):
        bienplacé = 0
        while étapetentative < tentative and bienplacé!=4:
            codemodifié : list = code.copy()
            étapetentative +=1
            étape : int = 0
            texte = input("Entrez 4 chiffres séparés par des virgules")
            texte = texte.strip()
            test = texte.split(",")
            
            while len(test) != 4:                                              #vérifie si le test est valide 
                print("Réessaie en mettant 4 chiffres")
                print("Entrez 4 chiffres séparés par des virgules")
                texte = input(">")
                test = texte.split(",")
            bienplacé = 0
            danslecode = 0
            
            
            #Test de la tentative comparé au code à trouver
            for chiffredutest in test:
                if int(chiffredutest) == codemodifié[étape]:
                    bienplacé += 1
                    codemodifié[étape]=-200
                elif int(chiffredutest) in codemodifié:
                    danslecode += 1
                    codemodifié[étape]=-200
                étape += 1
            print("\nVotre tentative était :",test)
            print("Il y a", bienplacé, "chiffres bien placés et,",danslecode,"chiffres dans le code mais mal placés")
        res = False
        if bienplacé == 4:
            res = True
            print("\n---------------------------------------------------------\nBRAVO! Vous avez craqué le code !")
        else :
            print("Vous n'avez pas réussi à trouver dans le nombre imparti de tentative")
            res=False
    return res


        
            
        
    
        
    
    