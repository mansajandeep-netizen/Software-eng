from BuilderCustomer.ICustomerBuilderClass import ICustomerBuilder
from BuilderCustomer.CustomerClass import Customer

'''
The Web App Builder puts all the fields into the Customer object
'''
class WebAppBuilder(ICustomerBuilder):

    def __init__(self) -> None:
        self.reset()

    def reset(self) -> None:
        self.__product = Customer()

    @property
    def product(self) -> Customer:#getResult method
        currentProduct = self.__product
        self.reset()#ready to build another customer
        return currentProduct

    def firstName(self, firstName: str) -> 'WebAppBuilder':
        self.__product.firstName = firstName
        return self

    def lastName(self, lastName: str) -> 'WebAppBuilder':
        self.__product.lastName = lastName
        return self

    def middleName(self, middleName: str) -> 'WebAppBuilder':
        self.__product.middleName = middleName
        return self

    def primaryEmail(self, primaryEmail: str) -> 'WebAppBuilder':
        self.__product.primaryEmail = primaryEmail
        return self

    def secondaryEmail(self, secondaryEmail: str) -> 'WebAppBuilder':
        self.__product.secondaryEmail = secondaryEmail
        return self

    def primaryMobileNumber(self, primaryMobileNumber: str) -> 'WebAppBuilder':
        self.__product.primaryMobileNumber = primaryMobileNumber
        return self

    def secondaryMobileNumber(self, secondaryMobileNumber: str) -> 'WebAppBuilder':
        self.__product.secondaryMobileNumber = secondaryMobileNumber
        return self
