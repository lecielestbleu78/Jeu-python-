def masque(gameState: dict):
    res = 1
    if gameState["inventaire"]["masque"]["durabilité"] <= 0:
        gameState["vie"] -= 10
        if gameState["vie"] <= 0:
            res = 0
    else:
        gameState["inventaire"]["masque"]["durabilité"] -= 5
    print("\nIl reste" , gameState["inventaire"]["masque"]["durabilité"], "durabilité à votre masque.")
    return res
