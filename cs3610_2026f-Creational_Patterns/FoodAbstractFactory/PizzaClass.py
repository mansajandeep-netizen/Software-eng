from FoodAbstractFactory.IProductClass import IProduct

from abc import ABC

'''
The abstract Pizza Class implements the IProduct interface
'''
class Pizza(IProduct, ABC):
    def __init__(self, price: int = 0, calories: int = 0, descr: str = "", size: str = "Small") -> None:
        self.__price = price
        self.__calories = calories
        self.__descr = descr
        self.__size = size

    def get_Price(self) -> int:
        return self.__price

    def get_Description(self) -> str:
        return f"{self.__descr}, {self.__size} ({self.__calories} cal) - ${self.__price}"
