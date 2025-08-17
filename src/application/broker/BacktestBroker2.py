from sfix.client.client import *
from sfix.client.dictionary import *
import sfix
from application.broker.PriceStreamer import PriceStreamer
from typing import Dict
from application.broker.Broker import Broker
from typing import List


class BacktestBroker2(Broker):
    PRACTICE_API_HOST = "api-fxpractice.oanda.com"
    PRACTICE_STREAM_HOST = "stream-fxpractice.oanda.com"
    LIVE_API_HOST = "api-fxtrade.oanda.com"
    LIVE_STREAM_HOST = "stream-fxtrade.oanda.com"
    PORT = "443"
    orders: Dict[str, sfix.SFIX_Order] = {}

    def __init__(self, accountid, streamer: PriceStreamer, is_live=False):
        ##region
        if is_live:
            host = self.LIVE_API_HOST
        else:
            host = self.PRACTICE_API_HOST

        super(BacktestBroker2, self).__init__(host, self.PORT)
        self.accountid = accountid
        self.api = None
        self.stream_api = None
        self.streamer = streamer
        ##endregion

    def process_price(self, candle: str):
        ##region
        self.on_price_event(candle)
        ##endregion

    def stream_prices(self, symbols: List[str] | None = None):
        """
        Refactored function to stream prices.
        It now cleanly separates command handling from core streaming logic.
        """
        ##region
        self.streamer.stream_prices(self.process_price)
        ##endregion

    def send_market_order(self, order: sfix.SFIX_Order):
        ##region
        if order.type.value == sfix.SFIX_OrderType.MARKET:
            # Here we actually receive order status from broker
            order.status = sfix.SFIX_OrderStatus.EXECUTED
            # Emulating bad execution
            if order.side.value == sfix.SFIX_OrderSide.BUY:
                order.price = order.price + 0.00005
            self.on_order_event(order)

        if order.type == sfix.SFIX_OrderType.LIMIT:
            self.orders[order.id] = order

        if order.type == sfix.SFIX_OrderType.STOP_LIMIT:
            self.orders[order.id] = order
        ##endregion

    def get_positions(self):
        ##region
        response = self.api.position.list(self.accountid)
        body = response.body
        positions = body.get("positions", [])
        for position in positions:
            symbol = position.instrument
            unrealized_pnl = position.unrealizedPL
            pnl = position.pl
            long = position.long
            short = position.short

            if short.units:
                self.on_position_event(symbol, False, short.units, unrealized_pnl, pnl)
            elif long.units:
                self.on_position_event(symbol, True, long.units, unrealized_pnl, pnl)
            else:
                self.on_position_event(symbol, None, 0, unrealized_pnl, pnl)
        ##endregion
