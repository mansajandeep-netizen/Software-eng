from FactoryMethodZoo.ZooClass import Zoo

'''
The Client Class manages the available zoos and uses the selected one
'''
class Client:
    def __init__(self, outputFormat: str = "text") -> None:
        self.__available_zoos: list[Zoo] = []
        self.__selected_zoo: Zoo = None
        self.__outputFormat = outputFormat

    def addZoo(self, zoo: Zoo) -> None:
        self.__available_zoos.append(zoo)
        print(f"{zoo.name} was added")

    def removeZoo(self, zooName: str) -> None:
        for zoo in self.__available_zoos:
            if zoo.name.lower() == zooName.lower():
                self.__available_zoos.remove(zoo)
                if self.__selected_zoo == zoo:
                    self.__selected_zoo = None
                print(f"{zoo.name} was removed")
                return
        print(f"Zoo {zooName} Not Found")

    def selectZoo(self, zooName: str) -> Zoo:
        try:
            for zoo in self.__available_zoos:
                if zoo.name.lower() == zooName.lower():
                    self.__selected_zoo = zoo
                    return self.__selected_zoo
            raise Exception(f"Zoo {zooName} Not Found")
        except Exception as _e:
            print(_e)
        return None
