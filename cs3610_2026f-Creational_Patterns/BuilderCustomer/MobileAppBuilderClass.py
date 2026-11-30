from BuilderCustomer.ICustomerBuilderClass import ICustomerBuilder
from BuilderCustomer.CustomerClass import Customer

'''
The Mobile App Builder doesn't need middleName, secondaryEmail and secondaryMobileNumber
'''
class MobileAppBuilder(ICustomerBuilder):

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.__product = Customer()

    @property
    def product(self) -> Customer:#getResult method
        currentProduct = self.__product
        self.reset()#ready to build another customer
        return currentProduct

    def firstName(self, firstName: str) -> 'MobileAppBuilder':
        self.__product.firstName = firstName
        return self

    def lastName(self, lastName: str) -> 'MobileAppBuilder':
        self.__product.lastName = lastName
        return self

    def middleName(self, middleName: str) -> 'MobileAppBuilder':
        return self #not needed for the mobile app

    def primaryEmail(self, primaryEmail: str) -> 'MobileAppBuilder':
        self.__product.primaryEmail = primaryEmail
        return self

    def secondaryEmail(self, secondaryEmail: str) -> 'MobileAppBuilder':
        return self #not needed for the mobile app

    def primaryMobileNumber(self, primaryMobileNumber: str) -> 'MobileAppBuilder':
        self.__product.primaryMobileNumber = primaryMobileNumber
        return self

    def secondaryMobileNumber(self, secondaryMobileNumber: str) -> 'MobileAppBuilder':
        return self #not needed for the mobile app
