import random
import time
def chargement_intro():
  print("\nChargement de la partie : ", end="", flush=True)
  for i in range(20):
    print("█", end="", flush=True)
    time.sleep(random.uniform(0.4, 0.6))
  print(" 100%")
  print("\nChargement terminé ")
  time.sleep(1)
  print("\nLancement de la partie.")
