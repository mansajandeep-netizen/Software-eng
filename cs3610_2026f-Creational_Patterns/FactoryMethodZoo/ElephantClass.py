from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Elephant Concrete Class implements the IAnimal interface
'''
class Elephant(IAnimal):

    def say(self) -> str:
        return "Trumpeting"
