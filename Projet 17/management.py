
from data import animals


def add_animal(animal):

    for a in animals:
        if a["animal_id"] == animal["animal_id"]:
            print("Impossible d'ajouter cet animal")
            return

    if animal["age"] < 0:
        print("Age invalide")
        return

    if animal["adoption_status"] not in ["disponible", "adopte"]:
        print("Statut invalide")
        return

    animals.append(animal)
    print("Animal ajoute avec succes")


def delete_animal(animal_id):

    for a in animals:
        if a["animal_id"] == animal_id:
            animals.remove(a)
            print("Fiche supprimee")
            return

    print("Animal n'existe pas")


def update_adoption_status(animal_id, status):

    if status not in ["disponible", "adopte"]:
        print("Statut invalide")
        return

    for a in animals:
        if a["animal_id"] == animal_id:
            a["adoption_status"] = status
            print("Statut modifie")
            return

    print("Animal n'existe pas")
