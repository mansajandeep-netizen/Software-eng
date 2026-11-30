from abc import ABC, abstractmethod

'''The Product Interface'''

class IProduct(ABC):

    @abstractmethod
    def get_Price(self) -> int:
        pass

    @abstractmethod
    def get_Description(self) -> str:
        pass
