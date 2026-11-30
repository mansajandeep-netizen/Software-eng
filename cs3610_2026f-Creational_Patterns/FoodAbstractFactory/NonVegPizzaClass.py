from FoodAbstractFactory.PizzaClass import Pizza

'''
The Non-Veg Pizza Concrete Class
'''
class NonVegPizza(Pizza):
    def __init__(self, price: int, cals: int, size: str, descr: str) -> None:
        super().__init__(price, cals, descr, size)
