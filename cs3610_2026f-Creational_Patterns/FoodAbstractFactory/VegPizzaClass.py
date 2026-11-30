from FoodAbstractFactory.PizzaClass import Pizza

'''
The Veg Pizza Concrete Class
'''
class VegPizza(Pizza):
    def __init__(self, price: int, cals: int, size: str, descr: str) -> None:
        super().__init__(price, cals, descr, size)

    def showVegPizzaAdver(self) -> str:
        return "Our Veg Pizza is loaded with fresh vegetables, order one today!"
