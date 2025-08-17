from domain.entities.Order import Order
from domain.valueObjects.Currency import Currency
from domain.valueObjects.Money import Money
from domain.valueObjects.OrderSide import OrderSide
from domain.valueObjects.OrderStatus import OrderStatus
from domain.valueObjects.OrderType import OrderType


class OrderRepository:

    def updateType(self, order: Order, type: str):
        order.type = OrderType(type)
        return

    def updateStatus(self, order: Order, status: str):
        order.status = OrderStatus(status)
        return

    def updateSide(self, order: Order, side: str):
        order.side = OrderSide(side)
        return

    def updateSize(self, order: Order, size: float):
        order.size = size
        return

    def updatePrice(self, order: Order, amount: float, currency: str):
        symbol = Currency(currency)
        order.price = Money(amount, symbol)
        return
