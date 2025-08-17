from abc import abstractmethod
from collections.abc import Callable
import queue
from application.broker.MarketDataFeeder import MarketDataFeeder


class PriceStreamer(object):
    def __init__(
        self,
        feeder: MarketDataFeeder,
        command_queue: queue.Queue,
        market_update_queue: queue.Queue,
    ):
        """
        Initializes the streamer by loading data and setting up queues.
        """
        ##region
        self.command_queue = command_queue
        self.market_update_queue = market_update_queue
        self.feeder = feeder
        ##endregion

    @abstractmethod
    def stream_prices(self, func: Callable[[str], None]):
        """
        Continuously stream prices from a broker.
        """
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion
