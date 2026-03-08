from abc import ABC, abstractmethod

class Animal(ABC):
    
    nb_animaux=0
    
    def __init__(self,nom,age,prix):
        self.nom=nom
        self.age=age
        self.__prix=prix
        Animal.nb_animaux += 1
                
    @abstractmethod
    def parler(self):pass
    
    @abstractmethod
    def decrire(self):pass
    
    
    def vendre(self):
        print(f"Le {self.nom} est vendu pour {self.prix} euros.")

    @property
    def prix(self):
        return self.__prix
    
    @prix.setter
    def prix(self,prix):
        if prix>0:
            self.__prix=prix
        else:
            print("Le prix doit être positif.")
    
    
    
    
            

    
    
    
