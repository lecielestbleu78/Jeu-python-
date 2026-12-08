import sys
import time


def texte_asc(texte, delai=0.04):
  for caractere in texte:
    sys.stdout.write(caractere)
    sys.stdout.flush()
    time.sleep(delai)
  print()
  



