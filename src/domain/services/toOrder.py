from typing import List, Tuple
from application.fix.fixDictionary import OrderSide, OrderStatus, OrderType, Tag
from domain.factories.OrderFactory import OrderFactory

factory = OrderFactory()


def to_order(list: List[Tuple[int, str]]):
    ##region
    value = lambda x: list[x.value][1]
    double = lambda x: float(list[x.value][1])
    integer = lambda x: int(list[x.value][1])

    factory.setId(value(Tag.CLIENT_ORDER_ID))
    factory.setType(__type(integer(Tag.ORDER_TYPE)))
    factory.setStatus(__status(integer(Tag.ORDER_STATUS)))
    factory.setSide(__side(integer(Tag.SIDE)))
    factory.setSize(integer(Tag.QUANTITY))
    factory.setPrice(double(Tag.PRICE))
    return factory.build()
    ##endregion


def __side(side: int) -> str:
    ##region
    if side == OrderSide.BUY.value:
        return "buy"
    if side == OrderSide.SELL.value:
        return "sell"
    raise ValueError("Unexpected value")
    ##endregion


def __status(status: int) -> str:
    ##region
    if status == OrderStatus.CANCELLED.value:
        return "cancelled"
    if status == OrderStatus.REJECTED.value:
        return "rejected"
    if status == OrderStatus.PENDING.value:
        return "pending"
    if status == OrderStatus.EXECUTED.value:
        return "executed"
    raise ValueError("Unexpected value")
    ##endregion


def __type(type: int) -> str:
    ##region
    if type == OrderType.MARKET.value:
        return "market"
    raise ValueError("Unexpected value")
    ##endregion
