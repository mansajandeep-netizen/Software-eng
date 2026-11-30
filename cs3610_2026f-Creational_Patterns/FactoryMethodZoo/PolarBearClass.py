from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Polar Bear Concrete Class implements the IAnimal interface
'''
class PolarBear(IAnimal):

    def say(self) -> str:
        return "Growling"
