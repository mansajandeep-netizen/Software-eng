from typing import Type
from BuilderCustomer.ICustomerBuilderClass import ICustomerBuilder
from BuilderCustomer.CustomerClass import Customer

'''
The Director runs the building steps in the required order:
firstName, middleName, lastName, primaryEmail, secondaryEmail, primaryMobileNumber, secondaryMobileNumber
'''
class CustomerDirector:
    def __init__(self) -> None:
        self.__builder = None

    @property
    def builder(self) -> ICustomerBuilder:
        return self.__builder

    @builder.setter
    def builder(self, builder: Type[ICustomerBuilder]) -> None:
        self.__builder = builder

    def makeCustomer(self, firstName: str, lastName: str, primaryEmail: str, primaryMobileNumber: str,
                     middleName: str = "", secondaryEmail: str = "", secondaryMobileNumber: str = "") -> Customer:
        self.builder.firstName(firstName) \
            .middleName(middleName) \
            .lastName(lastName) \
            .primaryEmail(primaryEmail) \
            .secondaryEmail(secondaryEmail) \
            .primaryMobileNumber(primaryMobileNumber) \
            .secondaryMobileNumber(secondaryMobileNumber)

        return self.builder.product
