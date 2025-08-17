import time
import queue
from collections.abc import Callable
from application.broker.MarketDataFeeder import MarketDataFeeder
from application.broker.PriceStreamer import PriceStreamer
from application.broker.CommandProcessor import CommandProcessor
from sfix import sfix_createBuffer, sfix_compose
from sfix.client.client import *
from sfix.client.dictionary import *


class BacktestPriceStreamer(PriceStreamer):
    """
    Emulates a market data streamer for a trading bot.
    It reads from a CSV file and streams the data, prioritizing user commands
    over market updates.
    """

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
        super(BacktestPriceStreamer, self).__init__(
            feeder, command_queue, market_update_queue
        )
        self.command_processor = CommandProcessor(self)
        ##endregion

    def stream_prices(self, func: Callable[[str], None]):
        """
        The main loop for the price streamer.
        It processes user commands and market updates from their respective queues.
        """
        while True:
            # === 1. Try to get a command. Wait for a second if no command is available.
            # This is more efficient than a tight polling loop when the feeder is stopped.
            try:
                command = self.command_queue.get(timeout=1)
                self.command_processor.handle_command(command)
            except queue.Empty:
                pass

            # === 2. Process a market update ONLY if the feeder is running ===
            if self.feeder.is_running():
                try:
                    bar = self.feeder.market_update_queue.get_nowait()
                    pairs = self._create_pairs(bar)
                    buffer = sfix_createBuffer(13)
                    msg = sfix_compose(buffer, "C", pairs)
                    func(msg)
                except queue.Empty:
                    # If no market update, wait briefly to prevent a tight loop.
                    # The `timeout` on the command queue handles most of this.
                    pass
            # If feeder is not running, the command queue's `timeout` handles the waiting,
            # so no additional sleep is needed here.

    def _create_pairs(self, candle: dict[str, str]) -> Array[SFIX_Pair]:
        ##region
        toFloat = lambda x: f"{float(candle[x]):.10f}".encode("utf-8")
        toString = lambda x: str(x).encode("utf-8")
        pairs = (SFIX_Pair * 13)()
        pairs[0] = SFIX_Pair(Tag.HIGH.value, toString(candle["high"]))
        pairs[1] = SFIX_Pair(Tag.OPEN.value, toString(candle["open"]))
        pairs[2] = SFIX_Pair(Tag.CLOSE.value, toString(candle["close"]))
        pairs[3] = SFIX_Pair(Tag.LOW.value, toString(candle["low"]))
        pairs[4] = SFIX_Pair(Tag.DATE.value, toString(candle["date"]))
        pairs[5] = SFIX_Pair(Tag.TIME.value, toString(candle["time"]))
        pairs[6] = SFIX_Pair(Tag.TIMESTAMP.value, toString(int(time.time())))
        pairs[7] = SFIX_Pair(Tag.UP_VOLUME.value, toFloat("volume"))
        pairs[8] = SFIX_Pair(Tag.DOWN_VOLUME.value, toFloat("volume"))
        pairs[9] = SFIX_Pair(Tag.TOTAL_VOLUME.value, toFloat("volume"))
        pairs[10] = SFIX_Pair(Tag.UP_TICKS.value, toString(2))
        pairs[11] = SFIX_Pair(Tag.DOWN_TICKS.value, toString(2))
        pairs[12] = SFIX_Pair(Tag.TOTAL_TICKS.value, toString(2))
        return pairs
        ##endregion
