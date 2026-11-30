from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Moose Concrete Class implements the IAnimal interface
'''
class Moose(IAnimal):

    def say(self) -> str:
        return "Bellowing"
