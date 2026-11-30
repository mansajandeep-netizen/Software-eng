from FactoryMethodZoo.IAnimalClass import IAnimal

from abc import ABC, abstractmethod

'''
The abstract Zoo Class (Creator)
create_animals() is the factory method, every concrete zoo decides which animals it has
'''
class Zoo(ABC):
    def __init__(self, name: str) -> None:
        self.__name = name
        self.__animals: list[IAnimal] = self.create_animals()

    @property
    def name(self) -> str:
        return self.__name

    @abstractmethod
    def create_animals(self) -> list[IAnimal]:
        pass

    def get_itinerary(self) -> str:
        return f"Welcome to the {self.__name}!"

    def show_animals(self) -> None:
        print(f"Animals of the {self.__name}:")
        for animal in self.__animals:
            print(f"The {animal.__class__.__name__} says: {animal.say()}")
