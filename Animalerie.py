
import Animal


class Animalerie:
    def __init__(self,nom,aminaux):
        self.__nom = nom
        self.__aminaux = aminaux


    def ajouter(self, animal):
        self.__aminaux.append(animal)
        
    def vendre_animal(self, animal):
        if animal in self.__aminaux:
            animal.vendre()
            self.__aminaux.remove(animal)
        else:
            print(f"{animal.nom} n'est pas disponible à la vente.")
        

    def nv_animaux(self):
        return Animal.nb_animaux


    def afficher_catalogue(self):
        print(f"Catalogue de l'animalerie {self.__nom}:")
        for i,animal in enumerate(self.__aminaux):
            print(f"animal numero {i+1}: {animal.nom}")
            animal.decrire()

    def rechercher_par_type(self, type_animal):
        for animal in self.__aminaux:
            if isinstance(animal, type_animal):
                print(f"{animal.nom} est un {type_animal.__name__}.")
                







