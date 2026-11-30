from FoodAbstractFactory.FoodAppClass import FoodApp
from FoodAbstractFactory.VegBurgerClass import VegBurger
from FoodAbstractFactory.VegPizzaClass import VegPizza

def foodApp():
    app = FoodApp()

    print("Vegetarian order:")
    vegOrder = app.makeOrder(['Veg Burger', 'Veg Pizza'])
    print(app.getOrderDescription(vegOrder))

    for product in vegOrder:
        if isinstance(product, VegBurger):
            print(product.showVegBurgerAdver())
        elif isinstance(product, VegPizza):
            print(product.showVegPizzaAdver())

    print()
    print("Non-Vegetarian order:")
    nonVegOrder = app.makeOrder(['Non-Veg Burger', 'Non-Veg Pizza', 'Fish Tacos'])
    print(app.getOrderDescription(nonVegOrder))
