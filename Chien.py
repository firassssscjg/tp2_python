
import Animal


class Chien(Animal):
    def __init__(self,nom,age,prix,race,dresse):
        super().__init__(nom,age,prix)
        self.dresse=dresse
        self.race=race
        
        
    def parler(self):
        print("Woof!")
        
    def decrire(self):
        print(f"Le chien s'appelle {self.nom}, il a {self.age} ans, il est de race {self.race} et il porte une {self.dresse}.")
        
    def faire_la_patte(self):
        print(f"{self.nom} fait la patte.")
        
            
        
    