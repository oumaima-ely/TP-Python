nombre = int(input("Entrez un entier positif : "))

k = 0
temp = nombre
while temp > 0:
    k += 1
    temp //= 10

somme = 0
temp = nombre
while temp > 0:
    chiffre = temp % 10
    somme += chiffre ** k
    temp //= 10

if nombre > 0 and somme == nombre:
    print(nombre, "est un nombre d'Armstrong")
else:
    print(nombre, "n'est pas un nombre d'Armstrong")

N = int(input("Entrez N : "))
print("Nombres d'Armstrong entre 1 et", N, ":")

for x in range(1, N + 1):
    k = 0
    temp = x
    while temp > 0:
        k += 1
        temp //= 10

    somme = 0
    temp = x
    while temp > 0:
        somme += (temp % 10) ** k
        temp //= 10

    if somme == x:
        print(x)