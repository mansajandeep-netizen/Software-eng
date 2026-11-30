'''
The Customer Class (Product), it is assembled step by step by a builder
'''
class Customer:
    def __init__(self) -> None:
        self.__firstName = ""
        self.__middleName = ""
        self.__lastName = ""
        self.__primaryEmail = ""
        self.__secondaryEmail = ""
        self.__primaryMobileNumber = ""
        self.__secondaryMobileNumber = ""

    @property
    def firstName(self) -> str:
        return self.__firstName

    @firstName.setter
    def firstName(self, value: str) -> None:
        self.__firstName = value

    @property
    def middleName(self) -> str:
        return self.__middleName

    @middleName.setter
    def middleName(self, value: str) -> None:
        self.__middleName = value

    @property
    def lastName(self) -> str:
        return self.__lastName

    @lastName.setter
    def lastName(self, value: str) -> None:
        self.__lastName = value

    @property
    def primaryEmail(self) -> str:
        return self.__primaryEmail

    @primaryEmail.setter
    def primaryEmail(self, value: str) -> None:
        self.__primaryEmail = value

    @property
    def secondaryEmail(self) -> str:
        return self.__secondaryEmail

    @secondaryEmail.setter
    def secondaryEmail(self, value: str) -> None:
        self.__secondaryEmail = value

    @property
    def primaryMobileNumber(self) -> str:
        return self.__primaryMobileNumber

    @primaryMobileNumber.setter
    def primaryMobileNumber(self, value: str) -> None:
        self.__primaryMobileNumber = value

    @property
    def secondaryMobileNumber(self) -> str:
        return self.__secondaryMobileNumber

    @secondaryMobileNumber.setter
    def secondaryMobileNumber(self, value: str) -> None:
        self.__secondaryMobileNumber = value
