from domain.valueObjects.Currency import Currency

# from typing import Literal
# type Currency = Literal["BTC"]


class Money:
    def __init__(self, amount: float, currency: Currency):
        self.__amount = amount
        self.__currency = currency
        self.validate()

    @property
    def amount(self):
        return self.__amount

    @property
    def currency(self):
        return self.__currency

    @staticmethod
    def add(a: "Money", b: "Money"):
        if not _validateCurrency(a, b):
            raise ValueError("Cannot perform addition: currencies are not the same")
        return Money(a.__amount + b.__amount, a.__currency)

    @staticmethod
    def subtract(a: "Money", b: "Money"):
        if not _validateCurrency(a, b):
            raise ValueError("Cannot perform subtraction: currencies are not the same")
        return Money(a.__amount - b.__amount, a.__currency)

    @staticmethod
    def multiply(a: "Money", b: "Money"):
        if not _validateCurrency(a, b):
            raise ValueError(
                "Cannot perform muliplication: currencies are not the same"
            )
        return Money(a.__amount * b.__amount, a.__currency)

    @staticmethod
    def compare(a: "Money", b: "Money"):
        _validateCurrency(a, b)
        if a.__amount > b.__amount:
            return 1
        if a.__amount < b.__amount:
            return -1
        return 0

    def validate(self):
        if self.__amount <= 0:
            raise ValueError("Amount must be higher than 0")


def _validateCurrency(a: Money, b: Money):
    return a.__currency.value == b.__currency.value
