from FactoryMethodZoo.ZooClass import Zoo
from FactoryMethodZoo.IAnimalClass import IAnimal
from FactoryMethodZoo.GrizzlyBearClass import GrizzlyBear
from FactoryMethodZoo.MooseClass import Moose
from FactoryMethodZoo.PenguinClass import Penguin

'''
The Calgary Zoo Concrete Creator
'''
class CalgaryZoo(Zoo):
    def __init__(self) -> None:
        super().__init__("Calgary Zoo")

    def create_animals(self) -> list[IAnimal]:
        return [GrizzlyBear(), Moose(), Penguin()]

    def get_itinerary(self) -> str:
        return "Welcome to the Calgary Zoo! Our Itinerary: 1) Penguin Plunge. 2) Wild Canada."
