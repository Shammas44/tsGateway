from application.broker.Broker import Broker


class BacktestBroker(Broker):
    PRACTICE_API_HOST = "api-fxpractice.oanda.com"
    PRACTICE_STREAM_HOST = "stream-fxpractice.oanda.com"
    LIVE_API_HOST = "api-fxtrade.oanda.com"
    LIVE_STREAM_HOST = "stream-fxtrade.oanda.com"
    PORT = "443"

    def __init__(self, accountid, token, is_live=False):
        ##region
        if is_live:
            host = self.LIVE_API_HOST
            stream_host = self.LIVE_STREAM_HOST
        else:
            host = self.PRACTICE_API_HOST
            stream_host = self.PRACTICE_STREAM_HOST

        super(BacktestBroker, self).__init__(host, self.PORT)

        self.accountid = accountid
        self.token = token

        self.api = None
        self.stream_api = None
        ##endregion

    def get_prices(self, symbols=[]):
        ##region
        response = self.api.pricing.get(
            self.accountid,
            instruments=",".join(symbols),
            snapshot=True,
            includeUnitsAvailable=False,
        )
        body = response.body
        prices = body.get("prices", [])
        for price in prices:
            self.process_price(price)
        ##endregion

    def process_price(self, price):
        ##region
        symbol = price.instrument

        if not symbol:
            print("Price symbol is empty!")
            return

        bids = price.bids or []
        price_bucket_bid = bids[0] if bids and len(bids) > 0 else None
        bid = price_bucket_bid.price if price_bucket_bid else 0

        asks = price.asks or []
        price_bucket_ask = asks[0] if asks and len(asks) > 0 else None
        ask = price_bucket_ask.price if price_bucket_ask else 0

        self.on_price_event(symbol, bid, ask)
        ##endregion

    def stream_prices(self, symbols=[]):
        ##region
        response = self.stream_api.pricing.stream(
            self.accountid, instruments=",".join(symbols), snapshot=True
        )

        for msg_type, msg in response.parts():
            if msg_type == "pricing.Heartbeat":
                continue
            elif msg_type == "pricing.ClientPrice":
                self.process_price(msg)
        ##endregion

    def send_market_order(self, symbol, quantity, is_buy):
        ##region
        response = self.api.order.market(
            self.accountid,
            units=abs(quantity) * (1 if is_buy else -1),
            instrument=symbol,
            type="MARKET",
        )
        if response.status != 201:
            self.on_order_event(symbol, quantity, is_buy, None, "NOT_FILLED")
            return

        body = response.body
        if "orderCancelTransaction" in body:
            self.on_order_event(symbol, quantity, is_buy, None, "NOT_FILLED")
            return

        transaction_id = body.get("lastTransactionID", None)
        self.on_order_event(symbol, quantity, is_buy, transaction_id, "FILLED")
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
