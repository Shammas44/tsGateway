from ctypes import POINTER, cast, byref, sizeof, create_string_buffer
from domain.services.engineService import send
from sfix.client.client import sfix_parse, sfix_listLength
from sfix.domain.Order import sfix_order_constructor, sfix_order_validate
from sfix.client.dictionary import Tag
from sfix.ccore.lib import SFIX_KeyValue
from application.broker.Broker import Broker
import sfix

SFIX_KeyValue_Array_Type = SFIX_KeyValue * 256


class Trader(object):
    def __init__(self, broker: Broker, symbol=None, units=1, resample_interval="60s"):
        ##region
        """
        A trading platform that trades on one side
            based on a mean-reverting algorithm.

        :param broker: Broker object
        :param symbol: A str object recognized by the broker for trading
        :param units: Number of units to trade
        :param resample_interval: Frequency for resampling price time series
        """
        self.broker: Broker = self.setup_broker(broker)
        self.symbol = symbol
        self.resample_interval = resample_interval
        self.units = units
        self.pnl, self.upnl = 0, 0
        self.position = 0
        ##endregion

    def setup_broker(self, broker: Broker):
        ##region
        broker.on_price_event = self.on_price_event
        broker.on_order_event = self.on_order_event
        broker.on_position_event = self.on_position_event
        return broker
        ##endregion

    def on_price_event(self, candle):
        ##region
        self.generate_signals_and_think(candle)
        ##endregion

    def get_positions(self):
        ##region
        try:
            self.broker.get_positions()
        except Exception as ex:
            print("get_positions error:", ex)
        ##endregion

    # def on_order_event(self, order: Order):
    def on_order_event(self, order: sfix.SFIX_Order):
        ##region
        if order.status.value == sfix.SFIX_OrderStatus.EXECUTED:
            # order.print(byref(order), True)
            msg = create_string_buffer(sfix.SFIX_MSG_SIZE(sfix.SFIX_ORDER_PROPERTY_LEN))
            order.toSfix(order, msg)
            string = msg.value.decode("utf-8")
            send(string)
        ##endregion

    def on_position_event(self, symbol, is_long, units, upnl, pnl):
        ##region
        if symbol == self.symbol:
            self.position = abs(units) * (1 if is_long else -1)
            self.pnl = pnl
            self.upnl = upnl
        ##endregion

    # def generate_signals_and_think(self, candle: Candle):
    def generate_signals_and_think(self, candle):
        ##region
        response = send(candle)
        values = sfix_parse(response)
        len = sfix_listLength(response)
        for x in range(len):
            offset = x * 256
            kv_array_type = SFIX_KeyValue * 256
            kv_array = kv_array_type(*values[offset : offset + 256])
            type = kv_array[Tag.MESSAGE_TYPE.value].value.decode("utf-8")
            if type == "O":
                print(len)
                print(response)
                order = sfix_order_constructor(kv_array)
                check = sfix_order_validate(kv_array)
                order.print(byref(order), True)
                if check:
                    self.broker.send_market_order(order)

        ##endregion

    def run(self):
        ##region
        self.broker.stream_prices()
        ##endregion
