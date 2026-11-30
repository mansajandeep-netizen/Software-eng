from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Grizzly Bear Concrete Class implements the IAnimal interface
'''
class GrizzlyBear(IAnimal):

    def say(self) -> str:
        return "Roaring"
