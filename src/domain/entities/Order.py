import sfix
from sfix import dictionary as d


def format_value(value):
    # #region
    if isinstance(value, d.OrderSide):
        return str(value.value).encode("utf-8")
    if isinstance(value, d.OrderStatus):
        return str(value.value).encode("utf-8")
    if isinstance(value, d.OrderType):
        return str(value.value).encode("utf-8")
    if isinstance(value, float):
        # Convert float to string without scientific notation
        return f"{value:.15f}".rstrip("0").rstrip(".").encode("utf-8")
    return str(value).encode("utf-8")
    # #endregion


def get_side(value: int) -> d.OrderSide:
    ##region
    n = d.OrderSide(value)
    if n is d.OrderSide.BUY:
        return d.OrderSide.BUY
    if n is d.OrderSide.SELL:
        return d.OrderSide.SELL
    raise ValueError("Unexpected value")
    ##endregion


def get_status(value: int) -> d.OrderStatus:
    ##region
    n = d.OrderStatus(value)
    if n is d.OrderStatus.CANCELLED:
        return d.OrderStatus.CANCELLED
    if n is d.OrderStatus.REJECTED:
        return d.OrderStatus.REJECTED
    if n is d.OrderStatus.PENDING:
        return d.OrderStatus.PENDING
    if n is d.OrderStatus.EXECUTED:
        return d.OrderStatus.EXECUTED
    raise ValueError("Unexpected value")
    ##endregion


def get_type(value: int) -> d.OrderType:
    ##region
    n = d.OrderType(value)
    if n is d.OrderType.MARKET:
        return d.OrderType.MARKET
    if n is d.OrderType.LIMIT:
        return d.OrderType.LIMIT
    if n is d.OrderType.STOP_LIMIT:
        return d.OrderType.STOP_LIMIT
    raise ValueError("Unexpected value")
    ##endregion


class Order:
    def __init__(
        self,
        id: str,
        timestamp: float,
        type: d.OrderType,
        status: d.OrderStatus,
        side: d.OrderSide,
        size: float,
        price: float,
        currency: str,
    ):
        ##region
        self.id = id
        self.timestamp = timestamp
        self.type = type
        self.status = status
        self.side = side
        self.size = size
        self.price = price
        self.currency = currency
        ##endregion

    def print(self):
        ##region
        print(f"\n=== Order '{self.id }' ===")
        print(f"timestamp: {self.timestamp}")
        print(f"type: {self.type}")
        print(f"status: {self.status}")
        print(f"side: {self.side}")
        print(f"size: {self.size}")
        print(f"price: {self.price}")
        print(f"currency: {self.currency}\n")
        ##endregion

    def to_fix(self):
        ##region
        pairsLength = 8
        pairs = (sfix.SFIX_Pair * (pairsLength))(
            sfix.SFIX_Pair(d.Tag.CLIENT_ORDER_ID.value, format_value(self.id)),
            sfix.SFIX_Pair(d.Tag.TIMESTAMP.value, format_value(self.timestamp)),
            sfix.SFIX_Pair(d.Tag.ORDER_TYPE.value, format_value(self.type)),
            sfix.SFIX_Pair(d.Tag.ORDER_STATUS.value, format_value(self.status)),
            sfix.SFIX_Pair(d.Tag.SIDE.value, format_value(self.side)),
            sfix.SFIX_Pair(d.Tag.QUANTITY.value, format_value(self.size)),
            sfix.SFIX_Pair(d.Tag.PRICE.value, format_value(self.price)),
            sfix.SFIX_Pair(d.Tag.SYMBOL.value, format_value(self.currency)),
        )
        buffer = sfix.sfix_createBuffer(pairsLength)
        return sfix.sfix_compose(buffer, "O", pairs)
        ##endregion

    @staticmethod
    def from_fix(message):
        ##region
        """
        :param message: POINTER(SFIX_KeyValue)
        """
        string = lambda x: message[x.value].value.decode("utf-8")
        double = lambda x: float(string(x))
        integer = lambda x: int(string(x))
        print("timestamp", message[d.Tag.TIMESTAMP])
        print("timestamp", message[d.Tag.TIMESTAMP.value].value)
        return Order(
            string(d.Tag.CLIENT_ORDER_ID),
            double(d.Tag.TIMESTAMP),
            get_type(integer(d.Tag.ORDER_TYPE)),
            get_status(integer(d.Tag.ORDER_STATUS)),
            get_side(integer(d.Tag.SIDE)),
            double(d.Tag.QUANTITY),
            double(d.Tag.PRICE),
            string(d.Tag.SYMBOL),
        )
        ##endregion
