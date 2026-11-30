from FoodAbstractFactory.ProductFactoryClass import ProductFactory
from FoodAbstractFactory.VegBurgerClass import VegBurger
from FoodAbstractFactory.VegPizzaClass import VegPizza

'''
The Concrete Factory for the Vegetarian products
'''
class VegProductFactory(ProductFactory):

    def createBurger(self, p: int, c: int, d: str) -> VegBurger:
        return VegBurger(p, c, d)

    def createPizza(self, p: int, c: int, s: str, d: str) -> VegPizza:
        return VegPizza(p, c, s, d)
