A = int(input("Nombre de bases A : "))
T = int(input("Nombre de bases T : "))
G = int(input("Nombre de bases G : "))
C = int(input("Nombre de bases C : "))

gc = ((G + C) / (A + T + G + C)) * 100

print("Le pourcentage de GC est :", gc, "%")