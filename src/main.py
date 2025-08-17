#!/usr/bin/env python3
from application.broker.BacktestMarketDataFeeder import BacktestMarketDataFeeder
from application.broker.BacktestPriceStreamer import BacktestPriceStreamer
from legacy.tsMetadata import TsMetadata
from application.broker.BacktestBroker2 import BacktestBroker2
from application.db.db import Db
from application.broker.Trader import Trader
from domain.services.engineService import reset_state, change_strategy
from application.api.api import run_api, command_queue, Command
import threading
import shelve
import queue

# Open (or create) a persistent dictionary file
with shelve.open("config") as config:
    if "limit" not in config:
        config["limit"] = 0
    if "delay" not in config:
        config["delay"] = 0
    if "strategy" not in config:
        config["strategy"] = "none"


db = Db("db.sqlite")
file = "./data/BTCUSD-1m.SHORT.csv"
reset_state()

market_update_queue = queue.Queue()
feeder = BacktestMarketDataFeeder(file, market_update_queue)
streamer = BacktestPriceStreamer(feeder, command_queue, market_update_queue)
broker = BacktestBroker2(1234, streamer)
with shelve.open("config") as config:
    change_strategy(config.get("strategy", "none"))
    broker.candle_delay = config.get("delay", 0)
    broker.candle_limit = config.get("limit", 0)
trader = Trader(broker, "BTC")


def run_broker():
    ##region
    trader.run()
    ##endregion


if __name__ == "__main__":
    # Start API server
    api_thread = threading.Thread(target=run_api, daemon=True)
    api_thread.start()

    # Start broker
    broker_thread = threading.Thread(target=run_broker)
    broker_thread.start()

    try:
        # Wait for all threads (or just one main thread if needed)
        broker_thread.join()
    except KeyboardInterrupt:
        print("Shutting down...")
        command_queue.put(None)  # If using a queue to signal shutdown
