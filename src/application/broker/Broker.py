from abc import abstractmethod
from sfix import SFIX_Order
from typing import List


def on_price_event(candle):
    pass


def on_order_event(order: SFIX_Order):
    pass


def on_position_event(symbol, x, units, unrealized_pnl, pnl):
    pass


class Broker(object):
    def __init__(self, host, port):
        ##region
        self.host = host
        self.port = port
        self.__price_event_handler = on_price_event
        self.__order_event_handler = on_order_event
        self.__position_event_handler = on_position_event
        ##endregion

    @property
    def on_price_event(self):
        ##region
        """
        Listeners will receive:
        symbol, bid, ask
        """
        return self.__price_event_handler
        ##endregion

    @on_price_event.setter
    def on_price_event(self, event_handler):
        ##region
        if not callable(event_handler):
            raise ValueError("price_event_handler must be callable")
        self.__price_event_handler = event_handler
        ##endregion

    @property
    def on_order_event(self):
        ##region
        """
        Listeners will receive:
        transaction_id
        """
        return self.__order_event_handler
        ##endregion

    @on_order_event.setter
    def on_order_event(self, event_handler):
        ##region
        self.__order_event_handler = event_handler
        ##endregion

    @property
    def on_position_event(self):
        ##region
        """
        Listeners will receive:
        symbol, is_long, units, unrealized_pnl, pnl
        """
        return self.__position_event_handler
        ##endregion

    @on_position_event.setter
    def on_position_event(self, event_handler):
        ##region
        self.__position_event_handler = event_handler
        ##endregion

    @abstractmethod
    def get_prices(self, symbols=[]):
        ##region
        """
        Query market prices from a broker
        :param symbols: list of symbols recognized by your broker
        """
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def stream_prices(self, symbols: List[str] | None = None):
        ##region
        """
        Continuously stream prices from a broker.
        :param symbols: list of symbols recognized by your broker
        """
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    # def send_market_order(self, order:Order):
    def send_market_order(self, order):
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion
