from FoodAbstractFactory.IProductClass import IProduct

from abc import ABC

'''
The abstract Burger Class implements the IProduct interface
'''
class Burger(IProduct, ABC):
    def __init__(self, price: int = 0, calories: int = 0, descr: str = "") -> None:
        self.__price = price
        self.__calories = calories
        self.__descr = descr

    def get_Price(self) -> int:
        return self.__price

    def get_Description(self) -> str:
        return f"{self.__descr} ({self.__calories} cal) - ${self.__price}"
