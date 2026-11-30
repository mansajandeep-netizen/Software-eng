from FactoryMethodZoo.ZooClass import Zoo
from FactoryMethodZoo.IAnimalClass import IAnimal
from FactoryMethodZoo.LionClass import Lion
from FactoryMethodZoo.ElephantClass import Elephant
from FactoryMethodZoo.PenguinClass import Penguin
from FactoryMethodZoo.PolarBearClass import PolarBear

'''
The Toronto Zoo Concrete Creator
'''
class TorontoZoo(Zoo):
    def __init__(self) -> None:
        super().__init__("Toronto Zoo")

    def create_animals(self) -> list[IAnimal]:
        return [Lion(), Elephant(), Penguin(), PolarBear()]

    def get_itinerary(self) -> str:
        return "Welcome to the Toronto Zoo! Our Itinerary: 1) African Savanna. 2) Tundra Trek."
