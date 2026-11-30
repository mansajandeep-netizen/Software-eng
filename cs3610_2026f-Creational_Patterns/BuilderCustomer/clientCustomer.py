from BuilderCustomer.CustomerDirectorClass import CustomerDirector
from BuilderCustomer.WebAppBuilderClass import WebAppBuilder
from BuilderCustomer.MobileAppBuilderClass import MobileAppBuilder

def showCustomer(customer) -> None:
    print(f"First Name: {customer.firstName}")
    print(f"Middle Name: {customer.middleName}")
    print(f"Last Name: {customer.lastName}")
    print(f"Primary Email: {customer.primaryEmail}")
    print(f"Secondary Email: {customer.secondaryEmail}")
    print(f"Primary Mobile Number: {customer.primaryMobileNumber}")
    print(f"Secondary Mobile Number: {customer.secondaryMobileNumber}")

def customerApp():
    director = CustomerDirector()

    print("Customer from the Web App:")
    director.builder = WebAppBuilder()
    webCustomer = director.makeCustomer("John", "Smith", "john.smith@gmail.com", "403-555-0101",
                                        middleName="Paul",
                                        secondaryEmail="jsmith@work.ca",
                                        secondaryMobileNumber="403-555-0199")
    showCustomer(webCustomer)

    print()
    print("Customer from the Mobile App:")
    director.builder = MobileAppBuilder()
    mobileCustomer = director.makeCustomer("John", "Smith", "john.smith@gmail.com", "403-555-0101",
                                           middleName="Paul",
                                           secondaryEmail="jsmith@work.ca",
                                           secondaryMobileNumber="403-555-0199")
    showCustomer(mobileCustomer)
