from abc import ABC, abstractmethod
from typing import Callable
from domain.entities.Candle import Candle

class Exchange(ABC):
    @abstractmethod
    def subscribeToCandle(self, func:Callable[[Candle],None]):
        pass
