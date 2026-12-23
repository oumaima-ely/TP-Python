# Exercice 4 : Recherche de sous-chaîne (sans l'opérateur "in" pour chercher)
texte = input("Entrez la chaîne principale : ")
motif = input("Entrez le motif : ")

texte = texte.upper()
motif = motif.upper()

n = len(texte)
m = len(motif)
trouve = False

if m == 0:
    print("Le motif est vide.")
else:
    # i : position de départ dans le texte
    for i in range(n - m + 1):
        j = 0
        while j < m and texte[i + j] == motif[j]:
            j += 1
        # tout le motif a été reconnu
        if j == m:
            print("Motif trouvé à l'indice", i)
            trouve = True

    if not trouve:
        print("Motif non trouvé.")