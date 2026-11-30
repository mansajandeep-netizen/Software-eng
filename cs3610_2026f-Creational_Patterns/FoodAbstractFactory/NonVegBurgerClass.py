from FoodAbstractFactory.BurgerClass import Burger

'''
The Non-Veg Burger Concrete Class
'''
class NonVegBurger(Burger):
    def __init__(self, price: int, cals: int, descr: str) -> None:
        super().__init__(price, cals, descr)
