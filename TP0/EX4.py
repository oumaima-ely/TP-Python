duree = int(input("Entrez la duree en minutes : "))

heures = duree // 60
minutes = duree % 60

print(duree, "minutes =", heures, "heures et", minutes, "minutes")