from abc import ABC, abstractmethod

'''
The Customer Builder interface, every step returns the builder
'''
class ICustomerBuilder(ABC):
    @property
    @abstractmethod
    def product(self) -> None:#getResult method --> Customer
        pass

    @abstractmethod
    def firstName(self, firstName: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def lastName(self, lastName: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def middleName(self, middleName: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def primaryEmail(self, primaryEmail: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def secondaryEmail(self, secondaryEmail: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def primaryMobileNumber(self, primaryMobileNumber: str) -> 'ICustomerBuilder':
        pass

    @abstractmethod
    def secondaryMobileNumber(self, secondaryMobileNumber: str) -> 'ICustomerBuilder':
        pass
