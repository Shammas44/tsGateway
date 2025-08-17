from domain.entities.Order import Order
from domain.valueObjects.Currency import Currency
from domain.valueObjects.Id import Id
from domain.valueObjects.Money import Money
from sfix.dictionary import OrderType, OrderSide, OrderType, OrderStatus
from domain.entities.Order import Order




class OrderFactory:

    def __init__(self):
        ##region
        self._id: str = None
        self._type: OrderType = None
        self._status: OrderStatus = None
        self._side: OrderSide = None
        self._size: float = None
        self._price: Money = None
        ##endregion

    def setId(self, value=""):
        ##region
        id = Id.randomId() if value == "" else Id(value)
        self._id = id.value
        return self
        ##endregion

    def setType(self, value=OrderType.MARKET):
        ##region
        self._type = value
        return self
        ##endregion

    def setStatus(self, value=OrderStatus.PENDING):
        ##region
        self._status = value
        return self
        ##endregion

    def setSide(self, value=OrderSide.BUY):
        ##region
        self._side = value
        return self
        ##endregion

    def setSize(self, value=1):
        ##region
        self._size = value
        return self
        ##endregion

    def setPrice(self, amount: float = 1, currency="BTC"):
        ##region
        currency = Currency(currency)
        self._price = Money(amount, currency)
        return self
        ##endregion

    def erease(self):
        ##region
        self._side = None
        self._size = None
        self._status = None
        self._type = None
        self._price = None
        self._id = None
        return self
        ##endregion

    def build(self):
        ##region
        if self._type == None:
            self.setType()
        if self._status == None:
            self.setStatus()
        if self._size == None:
            self.setSize()
        if self._side == None:
            self.setSide()
        if self._price == None:
            self.setPrice()
        if self._id == None:
            self.setId()

        order = Order(
            self._id,
            self._timestamp,
            self._type,
            self._status,
            self._side,
            self._size,
            self._price.amount,
            self._price.currency.value,
        )
        self.erease()
        return order
        ##endregion
