quantite = float(input("Entrez la quantite d'ADN (ng) : "))
volume = float(input("Entrez le volume (uL) : "))

concentration = quantite / volume

print("La concentration est :", concentration, "ng/uL")