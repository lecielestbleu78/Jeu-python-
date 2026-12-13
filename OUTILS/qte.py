import time
def qte(difficulté):
    liste :list = []
    deltat : float =0
    print("appuie le plus vite possible sur entrée")
    print("3")
    time.sleep(1.3)
    print("2")
    time.sleep(1.3)
    print("1")
    time.sleep(1.3)
    début = time.perf_counter()
    time.sleep(1.3)
    while deltat < 3:
        deltat = time.perf_counter() - début
        liste.append("1"+str(input("")))
    if len(liste)>= difficulté :
        print("Bravo vous avez réussi !")
        res = True
    else :
        print("Vous n'avez pas réussi...")
        res = False
    time.sleep(1)
    return res
    
    