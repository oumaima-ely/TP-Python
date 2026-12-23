
from data import load_animals, save_animals

from management import (
    add_animal,
    delete_animal,
    update_adoption_status
)

from display import (
    search_animal,
    display_oldest_animal,
    display_animals,
    display_top_species
)


def display_menu():

    print("\n===== ANIMAL SHELTER MANAGEMENT SYSTEM =====")
    print("1. Enregistrer un animal")
    print("2. Supprimer une fiche")
    print("3. Rechercher un animal")
    print("4. Afficher l'animal le plus age")
    print("5. Afficher tous les animaux")
    print("6. Modifier le statut d'adoption")
    print("7. Afficher l'espece la plus representee")
    print("0. Quitter")
    print("============================================")

load_animals()

def main():

    while True:

        display_menu()

        choice = input("Choisissez une option : ")

        match choice:

            case "1":
                        
                animal = {
                        "animal_id": int(input("Animal ID : ")),
                        "name": input("Nom : "),
                        "species": input("Espece : "),
                        "age": int(input("Age : ")),
                        "arrival_date": input("Date d'arrivee mm/dd/yyyy : "),
                        "adoption_status": input("Statut (disponible/adopte) : ")
                    }

                add_animal(animal)

            case "2":

                animal_id = int(input("Animal ID : "))
                delete_animal(animal_id)

            case "3":

                animal_id = int(input("Animal ID : "))
                search_animal(animal_id)

            case "4":

                display_oldest_animal()

            case "5":

                display_animals()

            case "6":

                animal_id = int(input("Animal ID : "))
                status = input("Nouveau statut : ")

                update_adoption_status(animal_id, status)

            case "7":

                display_top_species()

            case "0":

                save_animals()
                print("Donnees sauvegardees")
                print("Au revoir !")
                break

            case _:

                print("Choix invalide")


if __name__ == "__main__":
    main()
