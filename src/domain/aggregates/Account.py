from contracts.Exchange import Exchange
from domain.entities.Trader import Trader
from domain.entities.Order import Order
from domain.valueObjects.Id import Id
from domain.valueObjects.Money import Money


class Account:
    def __init__(self, id: Id, account: Trader, balance: Money, exchange: Exchange):
        self._id = id
        self._account = account
        self._orders = []
        self._balance = balance
        self._exchange = exchange

    @property
    def id(self):
        return self._id

    @property
    def balance(self):
        return self._balance

    def addOrders(self, order: Order):
        self._orders.append(order)
