
from data import animals


def search_animal(animal_id):

    for a in animals:
        if a["animal_id"] == animal_id:
            print(a)
            return

    print("Animal introuvable")


def display_oldest_animal():

    if not animals:
        print("La liste est vide")
        return

    oldest = animals[0]

    for a in animals:
        if a["age"] > oldest["age"]:
            oldest = a

    print("Animal le plus age :")
    print(oldest)


def display_animals():

    if not animals:
        print("La liste est vide")
        return

    for a in animals:
        print(a)


def display_top_species():

    if not animals:
        print("La liste est vide")
        return

    counts = {}

    for a in animals:
        species = a["species"]

        if species in counts:
            counts[species] += 1
        else:
            counts[species] = 1

    top = max(counts, key=counts.get)

    print("Espece la plus representee :", top)
    print("Nombre :", counts[top])
