import time
import queue
import threading
import csv
from application.broker.MarketDataFeeder import MarketDataFeeder


class BacktestMarketDataFeeder(MarketDataFeeder):
    """
    A dedicated class to feed market updates into a queue.
    It encapsulates the logic for reading data, managing its own state,
    and running in a separate thread.
    """
    def __init__(self, data_file: str, market_update_queue: queue.Queue):
        self.data_file = data_file
        self.market_update_queue = market_update_queue
        self._running = False
        self._thread = None
        self._file = None
        self._csv_reader = None
        
        try:
            # We don't read the whole file here, just check if it exists.
            with open(self.data_file, 'r') as f:
                self.total_candles = sum(1 for line in f) - 1 # -1 for header
        except FileNotFoundError:
            print(f"Error: CSV file '{self.data_file}' not found.")
            self.total_candles = 0

        self.candle_delay = 1
        self.candle_limit = self.total_candles
    
    def is_running(self):
        """Returns True if the feeder thread is currently active."""
        return self._running and self._thread and self._thread.is_alive()

    def start(self):
        """Starts the data feeding thread."""
        if not self.is_running():
            self._running = True
            self.current_data_index = 0
            self._thread = threading.Thread(target=self._run_loop)
            self._thread.start()

    def stop(self):
        """Stops the data feeding thread."""
        self._running = False
        if self._thread and self._thread.is_alive():
            self._thread.join()

    def pause(self):
        """Pauses the data feeding thread."""
        self.stop()
    
    def resume(self):
        """Resumes the data feeding thread from its current position."""
        self.start()

    def restart(self):
        """
        Restarts the data feed from the beginning.
        This method now correctly resets the file handler and reader.
        """
        # Stop the feeder first to ensure a clean state
        self.stop()
        
        # Reset the file and reader so the _run_loop opens them from the start
        if self._file:
            self._file.close()
        self.current_data_index = 0
        self._file = None
        self._csv_reader = None
        self.start()

    def set_delay(self, delay: int):
        self.candle_delay = delay

    def set_limit(self, limit: int):
        self.candle_limit = limit

    def _run_loop(self):
        """
        The internal loop that reads data and puts it in the queue.
        This method is now self-contained and handles the file's lifecycle.
        """
        try:
            # The file is opened here, and will be closed in the finally block
            self._file = open(self.data_file, 'r')
            self._csv_reader = csv.DictReader(self._file)
        except FileNotFoundError:
            print("Data feeder: file not found. Stopping.")
            self._running = False
            return
        
        try:
            # Skip to the correct position if resuming from a pause
            for _ in range(self.current_data_index):
                next(self._csv_reader, None)

            for row in self._csv_reader:
                if not self._running:
                    break
                
                self.market_update_queue.put(row)
                self.current_data_index += 1
                
                if self.current_data_index >= self.candle_limit:
                    print("Data feeder reached limit. Stopping.")
                    self._running = False
                    break
                
                if self.candle_delay > 0:
                    time.sleep(self.candle_delay)

        except FileNotFoundError:
            print("Data feeder: file not found. Stopping.")
        except Exception as e:
            print(f"An unexpected error occurred in feeder: {e}")
        finally:
            self._running = False
            print("Data feeder thread terminated.")
