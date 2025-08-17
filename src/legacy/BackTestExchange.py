from contracts.Exchange import Exchange
from typing import Callable, Any, Dict
from domain.entities.Candle import Candle
import csv


class BackTestExchange(Exchange):
    def __init__(self, csvPath: str):
        ##region
        f = open(csvPath)
        csvFile = csv.DictReader(f)
        self.__all_data = list(csvFile)
        ##endregion

    def subscribeToCandle(self, func: Callable[[Candle], None]):
        ##region
        counter = 0
        for bar in self.__all_data:
            candle = self.__getCandle(bar)
            func(candle)
            counter += 1
        ##endregion

    def unsubscribeToCandle(self):
        ##region
        return
        ##endregion

    def __getCandle(self, candle: dict[str, Any]) -> Candle:
        ##region
        return Candle.rowToCandle(candle)
        ##endregion
