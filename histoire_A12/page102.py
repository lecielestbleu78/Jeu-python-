from OUTILS.masque import masque
import time
def page102(gameState: dict) -> int:     
    res: int = -2
    print("\nLa grotte est calme mais un aboiement vous intrigue...")
    time.sleep(2)
    print("nUn bébé loup des lunes vous approche et à l'air intéressé par vous, il attend quelque chose.")
    if "os de gobelin" in gameState["inventaire"] is True :
        print("\nLe bébé loup essaie de prendre votre os de gobelin dans votre sac.")
    elif "viande de bouquetin" in gameState["inventaire"] is True :
        print("\nLe bébé loup essaie de prendre votre viande de bouquetin dans votre sac.")
    print("\nIl y arrive et vous suit maintenant.")
    gameState["familier"] = {"nom" :"bébé loup des lunes"}
    res = 108
    masque(gameState)
    return res