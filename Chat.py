
import Animal


class Chat(Animal):
    def __init__(self,nom,age,prix,poils,longueur_poils,inferie):
        super().__init__(nom,age,prix)
        self.poils=poils
        self.longueur_poils=longueur_poils
        self.inferie=inferie
        
    def parler(self):
        print("Meow!")
        
    def decrire(self):
        print(f"Le chat s'appelle {self.nom}, il a {self.age} ans, il a {self.poils} poils et il est {self.longueur_poils} cm long.")




