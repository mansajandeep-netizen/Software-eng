from FoodAbstractFactory.BurgerClass import Burger

'''
The Veg Burger Concrete Class
'''
class VegBurger(Burger):
    def __init__(self, price: int, cals: int, descr: str) -> None:
        super().__init__(price, cals, descr)

    def showVegBurgerAdver(self) -> str:
        return "Try our Veg Burger, 100% plant based and full of flavour!"
