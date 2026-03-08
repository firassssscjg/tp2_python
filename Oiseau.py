import Animal

class Oiseau(Animal):
    def __init__(self,nom,age,prix,espece,peut_voler,vole):
        super().__init__(nom,age,prix)
        self.espece=espece
        self.peut_voler=peut_voler
        self.vole=vole
        
    def parler(self):
        print("Tweet!")
        
    def decrire(self):
        print(f"L'oiseau s'appelle {self.nom}, il a {self.age} ans, il est de l'espèce {self.espece} et il peut voler: {self.vole}.")

    def chanter(self):
        print(f"{self.nom} chante une belle mélodie.")

