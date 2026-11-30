from abc import ABC, abstractmethod

'''The Animal Interface (Product)'''

class IAnimal(ABC):

    @abstractmethod
    def say(self) -> str:
        pass
