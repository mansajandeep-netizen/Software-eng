from FoodAbstractFactory.IProductClass import IProduct
from FoodAbstractFactory.ProductFactoryClass import ProductFactory
from FoodAbstractFactory.VegProductFactoryClass import VegProductFactory
from FoodAbstractFactory.NonVegProductFactoryClass import NonVegProductFactory

# price, calories, size, description of every product (size is only used by pizzas)
menu = {
    'veg burger': (8, 450, None, "Veg Burger with a grilled vegetable patty"),
    'veg pizza': (14, 900, "Medium", "Veg Pizza with peppers, olives and mushrooms"),
    'non-veg burger': (10, 650, None, "Non-Veg Burger with a beef patty"),
    'non-veg pizza': (16, 1100, "Large", "Non-Veg Pizza with pepperoni and chicken"),
}

'''
The Food App (Client), it only works with the ProductFactory and IProduct abstractions
'''
class FoodApp:
    def __init__(self) -> None:
        vegFactory = VegProductFactory()
        nonVegFactory = NonVegProductFactory()
        self._AvailableFood: dict[str, ProductFactory] = {
            'veg burger': vegFactory,
            'veg pizza': vegFactory,
            'non-veg burger': nonVegFactory,
            'non-veg pizza': nonVegFactory,
        }

    def makeOrder(self, prodNames: list[str]) -> list[IProduct]:
        order = []
        for prodName in prodNames:
            name = prodName.lower()
            try:
                if name not in self._AvailableFood:
                    raise Exception(f"Sorry, {prodName} is not on our menu")

                factory = self._AvailableFood[name]
                price, cals, size, descr = menu[name]
                if 'burger' in name:
                    order.append(factory.createBurger(price, cals, descr))
                elif 'pizza' in name:
                    order.append(factory.createPizza(price, cals, size, descr))
            except Exception as _e:
                print(_e)
        return order

    def getOrderDescription(self, products: list[IProduct]) -> str:
        lines = []
        total = 0
        for i, product in enumerate(products, start=1):
            lines.append(f"{i}) {product.get_Description()}")
            total += product.get_Price()
        lines.append(f"Total: ${total}")
        return "\n".join(lines)
