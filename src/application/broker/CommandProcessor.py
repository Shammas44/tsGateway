import shelve
from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Any
from application.broker.PriceStreamer import PriceStreamer
from domain.services.engineService import change_strategy, reset_state
import queue


class BotCommand(Enum):
    """
    An Enum to define all possible commands.
    This prevents typos and improves code clarity.
    """

    PAUSE = auto()
    RESTART = auto()
    START = auto()
    RESUME = auto()
    DELAY = auto()
    STRATEGY = auto()
    LIMIT = auto()


@dataclass
class Command:
    """
    A simple data class to hold a command and its arguments.
    """

    command: BotCommand
    args: List[Any]


class CommandProcessor:
    """
    Handles all logic related to processing commands from the queue.
    This component encapsulates the command-specific logic and configuration
    updates (e.g., using shelve).
    """

    def __init__(self, streamer: PriceStreamer):
        """
        Initializes the CommandProcessor with a reference to the main broker
        """
        ##region
        self.streamer = streamer
        self.feeder = streamer.feeder
        ##endregion

    def _update_config(self, key, value):
        """
        A helper method to safely update a value in the 'config' shelve file.
        """
        ##region
        with shelve.open("config") as config:
            config[key] = value
        ##endregion

    def handle_command(self, command: Command):
        """
        Handles the logic for a received command.
        """
        ##region
        print(f"Received command: {command.command} with args: {command.args}")

        if command.command == BotCommand.PAUSE:
            # 1. Pause the feeder
            self.feeder.pause()

            # 2. Drain the queue of any remaining old data after the feeder has stopped
            print("Draining market update queue after pausing...")
            while not self.feeder.market_update_queue.empty():
                try:
                    self.feeder.market_update_queue.get_nowait()
                except queue.Empty:
                    break
            print("Streamer paused.")

        elif command.command == BotCommand.RESUME:
            self.feeder.resume()
            print("Streamer resumed.")

        elif command.command == BotCommand.START:
            while not self.feeder.market_update_queue.empty():
                try:
                    self.feeder.market_update_queue.get_nowait()
                except queue.Empty:
                    break
            self.feeder.restart()
            print("Streamer restarted from the beginning.")

        elif command.command == BotCommand.DELAY:
            try:
                new_delay = int(command.args[0])
                if new_delay >= 0:
                    self.feeder.set_delay(new_delay)
                    with shelve.open("config") as config:
                        config["delay"] = new_delay
                    print(f"Delay changed to: {new_delay} seconds.")
            except (ValueError, IndexError):
                print("Invalid 'delay' command. Usage: delay <seconds>.")

        elif command.command == BotCommand.LIMIT:
            try:
                new_limit = int(command.args[0])
                if 0 <= new_limit <= self.feeder.total_candles:
                    self.feeder.set_limit(new_limit)
                    with shelve.open("config") as config:
                        config["limit"] = new_limit
                    print(f"Candle limit set to: {new_limit}.")
                else:
                    print(
                        f"Invalid 'limit' command. Must be between 0 and {self.feeder.total_candles}."
                    )
            except (ValueError, IndexError):
                print("Invalid 'limit' command. Usage: limit <number>.")

        elif command.command == BotCommand.STRATEGY:
            try:
                strategy_name = command.args[0]
                with shelve.open("config") as config:
                    config["strategy"] = strategy_name
                change_strategy(strategy_name)
            except IndexError:
                print("Invalid 'strategy' command. Usage: strategy <name>.")

        else:
            print(f"Unknown command: {command.command}")
        ##endregion
