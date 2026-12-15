import random
def mastermind(tentative):
    
    
    
    #Pose des variables
    liste  : list = []
    code : list = []
    bienplacé : int = 0
    danslecode : int = 0
    print("\n-------------------------------------------------------------------------------------------------------------------------------\nQuand vous entrerez un code vous verrez \n X pour signaler que le chiffre n'est pas dans le code,\n ✓  pour signaler que le chiffre est au bon endroit dans le code et enfin,\n ⁓  pour signaler que le chiffre est dans le code mais au mauvais endroit\n-------------------------------------------------------------------------------------------------------------------------------")
    
    
    
    
    #Création du code à trouver
    for i in range(4) :
        chiffre : int =random.randint(0,9)
        while chiffre in code :
            chiffre : int =random.randint(0,9)
        code.append(chiffre)
    étapetentative:int=0
    print(code)
    
    
    #tentative de trouver le code
    for i in range(tentative):
        bienplacé = 0
        while (étapetentative < tentative) and (bienplacé!=4):
            codemodifié : list = code.copy()
            étapetentative +=1
            étape : int = 0
            texte = input("\nEntrez 4 chiffres séparés par des virgules")
            texte = texte.strip()
            test = texte.split(",")
        
            
            while len(test) != 4:                                              #vérifie si le test est valide 
                print("\nRéessaie en mettant 4 chiffres")
                print("Entrez 4 chiffres séparés par des virgules")
                texte = input(">")
                test = texte.split(",")
            
            
            #Test de la tentative comparé au code à trouver
            étape : int = 0
            listevalidité : list = []
            for chiffredutest in test:
                if  int(chiffredutest) == codemodifié[étape]:
                    print("chiffre numéro",étape+1,"bien placé")
                    bienplacé+=1
                    listevalidité.append("✓")
                elif int(chiffredutest) in codemodifié:                   
                    print("chiffre numéro",étape+1,"dans le code mais mal placé")
                    listevalidité.append("⁓")
                else:
                    listevalidité.append("X")
                étape += 1
            print("\nVotre tentative était :",test)
            liste.append(test)
            liste.append(listevalidité)
            print(liste)
            for i in range (étapetentative):
                print(str(i+1)+"e tentative :")
                print(liste[2*i])
                print(liste[(2*i)+1])

        res = False
        if bienplacé == 4:
            res = True
            print("\n---------------------------------------------------------\nBRAVO! Vous avez craqué le code !")
        else :
            print("\nVous n'avez pas réussi à trouver dans le nombre imparti de tentative")
            res=False
        return res


    