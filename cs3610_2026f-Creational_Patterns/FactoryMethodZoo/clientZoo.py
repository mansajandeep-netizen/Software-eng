from FactoryMethodZoo.ClientClass import Client
from FactoryMethodZoo.TorontoZooClass import TorontoZoo
from FactoryMethodZoo.CalgaryZooClass import CalgaryZoo

def zooApp():
    client = Client()
    client.addZoo(TorontoZoo())
    client.addZoo(CalgaryZoo())

    for zooName in ['Toronto Zoo', 'Calgary Zoo', 'Edmonton Zoo']:
        print()
        zoo = client.selectZoo(zooName)
        if zoo:
            print(zoo.get_itinerary())
            zoo.show_animals()

    print()
    client.removeZoo('Calgary Zoo')
    if client.selectZoo('Calgary Zoo') is None:
        print("The Calgary Zoo is not available anymore")
