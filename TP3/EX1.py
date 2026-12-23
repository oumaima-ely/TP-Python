N=int(input("saisir le nbr: "))
while N<=0:
    N=int(input(" taper donner un entier stictement positif: "))
s=0
for i in range (1,N+1):
     s =s+(1/i)
print("la somme des N premiers termes de la série est: ",s)

# TP3
