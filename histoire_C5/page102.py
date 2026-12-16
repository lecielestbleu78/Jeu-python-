
import time
def page102(gameState: dict) -> int:     
    res: int = -2
    print("\nLa grotte est calme mais un aboiement vous intrigue...")
    time.sleep(2)
    print("\nUn bébé loup des lunes vous approche et à l'air intéressé par vous, il attend quelque chose.")
    time.sleep(2)
    if "os de gobelin" in gameState["inventaire"]:
        print("\nLe bébé loup essaie de prendre votre os de gobelin dans votre sac.")
        time.sleep(1)
        gameState["familier"] = {"nom" :"bébé loup des lunes"}
        gameState["inventaire"].pop("os de gobelin")
        print("\nIl y arrive et vous suit maintenant.")
        time.sleep(2)
    elif "viande de bouquetin" in gameState["inventaire"]:
        gameState["inventaire"].pop("viande de bouquetin")
        print("\nLe bébé loup essaie de prendre votre viande de bouquetin dans votre sac.")
        time.sleep(2)
        gameState["familier"] = {"nom" :"bébé loup des lunes"}
        print("\nIl y arrive et vous suit maintenant.")
        time.sleep(1)
    else:
        print("\nLe loup a eu peur de vous, il s'est enfui")
        time.sleep(2)
    res = 108
    return res
