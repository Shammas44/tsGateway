from abc import abstractmethod
import queue


class MarketDataFeeder:
    """
    A dedicated class to feed market updates into a queue.
    It encapsulates the logic for reading data, managing its own state,
    and running in a separate thread.
    """

    def __init__(self, market_update_queue: queue.Queue):
        self.market_update_queue = market_update_queue

    @abstractmethod
    def start(self) -> None:
        """Starts the data feeding thread."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def stop(self) -> None:
        """Stops the data feeding thread."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def resume(self) -> None:
        """Resume the data feeding thread."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def pause(self) -> None:
        """Pause the data feeding thread."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def restart(self) -> None:
        """Restart the data feeding thread."""
        ##region
        """Restarts the data feed from the beginning."""
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def set_delay(self, delay: int) -> None:
        """Set a delay between each market data processing."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion

    @abstractmethod
    def set_limit(self, limit: int) -> None:
        """Set a limit to the number of messages processed."""
        ##region
        raise NotImplementedError("Method is required!")
        ##endregion
