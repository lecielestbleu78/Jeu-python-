
import time
def page102(gameState: dict) -> int:     
    res: int = -2
    print("\nLa grotte est calme mais un aboiement vous intrigue...")
    time.sleep(2)
    print("\nUn bébé loup des lunes vous approche et à l'air intéressé par vous, il attend quelque chose.")
    if "os de gobelin" in gameState["inventaire"]:
        print("\nLe bébé loup essaie de prendre votre os de gobelin dans votre sac.")
        gameState["familier"] = {"nom" :"bébé loup des lunes"}
        gameState["inventaire"].remove("os de gobelin")
        print("\nIl y arrive et vous suit maintenant.")
    elif "viande de bouquetin" in gameState["inventaire"]:
        gameState["inventaire"].remove("viande de bouquetin")
        print("\nLe bébé loup essaie de prendre votre viande de bouquetin dans votre sac.")
        gameState["familier"] = {"nom" :"bébé loup des lunes"}
        print("\nIl y arrive et vous suit maintenant.")
    else:
        print("\nLe loup a eu peur de vous, il s'est enfui")
    res = 108
    return res