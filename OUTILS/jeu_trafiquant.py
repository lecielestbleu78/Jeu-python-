import random
import time
def jeu_trafiquant(gameState: dict):
#dialogue avec le trafiquant 
    print("\nCelui-ci se présente comme un trafiquant d'esclaves.")
    time.sleep(1)
    print("\n1 - Lui parler    2 - L'ignorer")
    choix : str = input("> ")
    while choix != "1" and choix != "2":
        choix : str = input("> ")
    if choix == "1":
        print("\n[Trafiquant] : Bonjour, je peux vous aider à ne pas partir explorer seul. Je peux vous vendre une arme pour 100 pièces d'or.")
        time.sleep(2)
        print("\n*Vous n'avez pas d'argent, que faire ?*")
        print("\n1 - Essayer de le convaincre de vous donner l'arme gratuitement    2 - Partir sans l'arme")
        choix : str = input("> ")
        while choix != "1" and choix != "2":
            choix : str = input("> ")
        if choix == "1":
            print("\n[Vous] : Je n'ai pas d'argent mais nous pouvons nous arranger autrement.")
            time.sleep(2)
            print("\n[Trafiquant] : Je ne peux pas vous donner l'arme gratuitement, mais je peux vous proposer un jeu de roulette russe.")
            time.sleep(2)
            print("\n*Le jeu se déroule dans une autre dimension où votre mort n'est pas réelle.")
            time.sleep(2)
            print("\n[Trafiquant] : Si vous gagnez, je vous donnerai l'arme gratuitement.")
            time.sleep(2)
            print("\n1 - Jouer à la roulette russe    2 - Refuser et partir")
            choix : str = input("> ")
            while choix != "1" and choix != "2":
                choix : str = input("> ")
            if choix == "1":
                print("\n[Vous] : Très bien, je suis prêt à jouer.")
                time.sleep(1)
                print("\n[Trafiquant] : Très bien, voici le revolver. Il y a une balle dans le barillet, vous avez 1 chance sur 6 de mourir.")
                time.sleep(2)
                print("\n*Vous devez maintenant tourner le barillet et appuyer sur la détente.*")
                time.sleep(2)
                roulette_russe(gameState)
            else:
                print("\n*Vous décidez de ne pas jouer à la roulette russe et de continuer votre chemin.*")
                time.sleep(2)
        else:
            print("\n*Vous décidez de partir et tant pis pour l'arme.*")
            time.sleep(2)
 
    else:
        print("\n*Vous décidez d'ignorer le trafiquant et de continuer votre chemin.*")
        time.sleep(2)


        
        
        
        
        
        
        
        
def roulette_russe(gameState: dict):
    #jeu de roulette russe avec des phrases choisi au hasard pour certain dialogues
    balles = [1, 0, 0, 0, 0, 0]
    random.shuffle(balles)
    resultat = 0
    phrase = ["Félicitations, à moi.", "Vous avez eu de la chance à mon tour.", "J'espère avoir autant de chance que vous.", "A moi de jouer.", "Place aux choses sérieuses.", "Je vais tenter ma chance.", "J'espère que la chance sera de mon côté.", "Je croise les doigts.", "J'espère que la balle ne sera pas pour moi.", "Je n'ai pas peur de mourir."]
    while resultat != 1 and len(balles) > 0:
        resultat = balles.pop()
        print("\nAppuyez sur Entrée pour tourner le barillet et tirer.")
        input()
        if resultat == 1:
            print("\n[Vous] : *BANG*")
            time.sleep(1)
            print("\n*La balle traverse votre crâne, vous êtes mort.*")
            time.sleep(2)

        elif resultat == 0:
            print("\n[Vous] : *CLICK*")
            time.sleep(1)
            print("\n*Vous avez eu de la chance, vous n'avez pas été touché par la balle.*")
            time.sleep(2)
            print("\n[Trafiquant] : ", random.choice(phrase))
            time.sleep(2)
            print("\n*Le trafiquant tourne le barillet et appuie sur la détente.*")
            resultat = balles.pop()
            if resultat == 1:
                time.sleep(2)
                print("\n[Trafiquant] : *BANG*")
                time.sleep(1)
                print("\n*La balle traverse le crâne du trafiquant, il est mort.*")
                time.sleep(2)
                print("\n[Vous] : J'ai gagné !")
                time.sleep(2)
                print("\n*Le trafiquant vous donne l'arme gratuitement.*")
                time.sleep(1)
                print("\n*Vous obtenez un pistolet abîmé.*")
                gameState["inventaire"]["arme"] = {"id": "pistolet", "atk" : {"nom" : "Balle spectrale [dégats : 5, affaiblissement : 3]" , "dégat" : 5, "affaiblissement" : 3}, "atkspé" : {"nom" : "Cendre des enfers [dégats : 13]", "dégat" : 13} , "atkult" : {"nom" : "Jugement du barillet [dégats : 40]" , "dégat" : 40 , "max" : 1}}
                time.sleep(2)
            elif resultat == 0:
                time.sleep(2)
                print("\n[Trafiquant] : *CLICK*")
                time.sleep(1)
                print("\n*Le trafiquant a eu de la chance, il n'a pas été touché par la balle.*")
                time.sleep(2)
                print("\n[Vous] : ", random.choice(phrase))
                time.sleep(1)





