from FoodAbstractFactory.BurgerClass import Burger
from FoodAbstractFactory.PizzaClass import Pizza

from abc import ABC, abstractmethod

'''
The Abstract Factory, it declares a method for every product of the family
'''
class ProductFactory(ABC):

    @abstractmethod
    def createBurger(self, p: int, c: int, d: str) -> Burger:
        pass

    @abstractmethod
    def createPizza(self, p: int, c: int, s: str, d: str) -> Pizza:
        pass
