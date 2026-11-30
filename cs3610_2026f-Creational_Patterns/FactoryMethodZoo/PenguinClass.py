from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Penguin Concrete Class implements the IAnimal interface
'''
class Penguin(IAnimal):

    def say(self) -> str:
        return "Squawking"
