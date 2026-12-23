import os

animals = []


def load_animals():
    
    with open("animal.txt", "r") as file:
        for line in file:
            fields = line.strip().split(",")
            animal = {
                "animal_id": int(fields[0]),
                "name": fields[1],
                "species": fields[2],
                "age": int(fields[3]),
                "arrival_date": fields[4],
                "adoption_status": fields[5]
                }
            animals.append(animal)


def save_animals():

    with open("animal.txt", "w") as file:

        for animal in animals:
            file.write(
                f"{animal['animal_id']},"
                f"{animal['name']},"
                f"{animal['species']},"
                f"{animal['age']},"
                f"{animal['arrival_date']},"
                f"{animal['adoption_status']}\n"
            )

    print("Fichier sauvegarde avec succes")