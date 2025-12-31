class Animal:
    def falar(self):
        print("Som genérico")
        
class Cachorro(Animal):
    def falar(self):
        print("Au Au")

class Gato(Animal):
    def falar(self):
        print("Miau")

animal_cachorro = Cachorro()
animal_gato = Gato()

animal_cachorro.falar()
animal_gato.falar()