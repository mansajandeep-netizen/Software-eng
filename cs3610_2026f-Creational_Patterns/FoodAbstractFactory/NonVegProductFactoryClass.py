from FoodAbstractFactory.ProductFactoryClass import ProductFactory
from FoodAbstractFactory.NonVegBurgerClass import NonVegBurger
from FoodAbstractFactory.NonVegPizzaClass import NonVegPizza

'''
The Concrete Factory for the Non-Vegetarian products
'''
class NonVegProductFactory(ProductFactory):

    def createBurger(self, p: int, c: int, d: str) -> NonVegBurger:
        return NonVegBurger(p, c, d)

    def createPizza(self, p: int, c: int, s: str, d: str) -> NonVegPizza:
        return NonVegPizza(p, c, s, d)
