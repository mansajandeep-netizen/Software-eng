from FactoryMethodZoo.IAnimalClass import IAnimal

'''
The Lion Concrete Class implements the IAnimal interface
'''
class Lion(IAnimal):

    def say(self) -> str:
        return "Roaring"
