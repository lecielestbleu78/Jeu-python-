import time
import random
def chargement(texte, cycles=random.randint(2,4), delai=0.5):
  for i in range(cycles):
    for points in [".", "..", "..."]:
      print(f"\r{texte}{points}   ", end="", flush=True)
      time.sleep(delai)
  print(f"\r{texte}...   ")

