import threading
from queue import Queue
from typing import List
import numpy as np
from sfix.client import dictionary as d
from sfix.client.client import sfix_parse


class TsMetadata:
    def __init__(self):
        self.F1, self.F2, self.F3 = (
            threading.Event(),
            threading.Event(),
            threading.Event(),
        )
        # self.candleFeed: Queue[Candle] = Queue()
        # self.ordersStream: Queue[Order] = Queue()
        self.lastPrice: float = 0
        # self.orders: List[Order] = []
        self.__marketPosition = 0
        self.__initialCapital: float = 1000
        self.__equity: float = 0
        self.__equityTimeseries: List[float] = []
        self.quotation: List[float] = []

    @property
    def marketPosition(self):
        return self.__marketPosition

    @property
    def initialCapital(self):
        return self.__initialCapital

    @property
    def equity(self):
        return self.__equity

    @property
    def equityTimeseries(self):
        return self.__equityTimeseries

    def drawDawn(self):
        return self.__equityTimeseries - np.maximum.accumulate(self.__equityTimeseries)

    # def updateEquity(self, bar: Candle):
    def updateEquity(self, bar):
        self.__equity += (bar.close - self.lastPrice) * self.__marketPosition
        self.__equityTimeseries.append(self.__equity)
        self.lastPrice = bar.close

    # def updateMarketPosition(self, order: Order):
    def updateMarketPosition(self, order):
        if order.status == "filled":
            self.orders.append(order)
            self.lastPrice = order.price
            if order.side == "buy":
                self.__marketPosition = self.__marketPosition + order.size
            if order.side == "sell":
                self.__marketPosition = self.__marketPosition - order.size


class State:
    def __init__(
        self,
        capital: float,
        market_position: float,
        equity: float,
        last_price: float,
        strategy: str,
        spread: float,
        broker_commision_dpm: float,
        number_of_trades: int,
    ):
        self.capital: float = capital
        self.market_position: float = market_position
        self.equity: float = equity
        self.last_price: float = last_price
        self.strategy: str = strategy
        self.spread: float = spread
        self.broker_commision_dpm: float = broker_commision_dpm
        self.number_of_trades: int = number_of_trades

    @staticmethod
    def from_fix(message: str):
        ##region
        list = sfix_parse(message)
        value = lambda x: list[x.value].value.decode("utf-8")
        double = lambda x: float(list[x.value].value.decode("utf-8"))
        integer = lambda x: int(list[x.value].value.decode("utf-8"))
        if value(d.Tag.MESSAGE_TYPE) != 'S':
            return

        return State(
            double(d.Tag.CAPITAL),
            double(d.Tag.MARKET_POSITION),
            double(d.Tag.EQUITY),
            double(d.Tag.LAST_PRICE),
            value(d.Tag.STRATEGY),
            double(d.Tag.SPREAD),
            double(d.Tag.BROKER_COMMISION_DPM),
            integer(d.Tag.NUMBER_OF_TRADES),
        )
        ##endregion

    def average_trade(self):
        ##region
        if self.number_of_trades > 0:
            return self.equity / self.number_of_trades
        return 0
        ##endregion

    def print(self):
        ##region
        print(f"\n=== State ===")
        print(f"capital: {self.capital:.10f}")
        print(f"market_position: {self.market_position:.10f}")
        print(f"equity: {self.equity:.10f}")
        print(f"last_price: {self.last_price:.10f}")
        print(f"strategy: {self.strategy}")
        print(f"spread: {self.spread}")
        print(f"broker_commision_dpm: {self.broker_commision_dpm}")
        print(f"number_of_trades: {self.number_of_trades}\n")
        ##endregion
