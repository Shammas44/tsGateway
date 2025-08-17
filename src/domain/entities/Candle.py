from typing import Dict
from datetime import datetime
import sfix
from sfix import dictionary as d


def to_string(value):
    ##region
    return str(value).encode("utf-8")
    ##endregion


class Candle:
    def __init__(
        self,
        timestamp: float,
        date: str,
        time: str,
        open: float,
        high: float,
        low: float,
        close: float,
        upVolume: int,
        downVolume: int,
        totalVolume: int,
        upTicks: int,
        downTicks: int,
        totalTicks: int,
    ):
        ##region
        self.timestamp = timestamp
        self.date = date
        self.time = time
        self.open = open
        self.high = high
        self.low = low
        self.close = close
        self.upVolume = upVolume
        self.downVolume = downVolume
        self.totalVolume = totalVolume
        self.upTicks = upTicks
        self.downTicks = downTicks
        self.totalTicks = totalTicks
        ##endregion

    def print(self):
        ##region
        print(f"\n=== Candle ===")
        print(f"timestamp: {self.timestamp}")
        print(f"date: {self.date}")
        print(f"time: {self.time}")
        print(f"open: {self.open}")
        print(f"high: {self.high}")
        print(f"low: {self.low}")
        print(f"close: {self.close}")
        print(f"upVolume: {self.upVolume}")
        print(f"downVolume: {self.downVolume}")
        print(f"upTicks: {self.upTicks}")
        print(f"downTicks: {self.downTicks}")
        print(f"totalTicks: {self.totalTicks}")
        ##endregion

    def to_fix(self) -> str:
        ##region
        pairsLength = 13
        pairs = (sfix.SFIX_Pair * (pairsLength))(
            sfix.SFIX_Pair(d.Tag.TIMESTAMP.value, to_string(self.timestamp)),
            sfix.SFIX_Pair(d.Tag.DATE.value, to_string(self.date)),
            sfix.SFIX_Pair(d.Tag.TIME.value, to_string(self.time)),
            sfix.SFIX_Pair(d.Tag.OPEN.value, to_string(self.open)),
            sfix.SFIX_Pair(d.Tag.HIGH.value, to_string(self.high)),
            sfix.SFIX_Pair(d.Tag.LOW.value, to_string(self.low)),
            sfix.SFIX_Pair(d.Tag.CLOSE.value, to_string(self.close)),
            sfix.SFIX_Pair(d.Tag.UP_VOLUME.value, to_string(self.upVolume)),
            sfix.SFIX_Pair(d.Tag.DOWN_VOLUME.value, to_string(self.downVolume)),
            sfix.SFIX_Pair(d.Tag.TOTAL_VOLUME.value, to_string(self.totalVolume)),
            sfix.SFIX_Pair(d.Tag.UP_TICKS.value, to_string(self.upTicks)),
            sfix.SFIX_Pair(d.Tag.DOWN_TICKS.value, to_string(self.downTicks)),
            sfix.SFIX_Pair(d.Tag.TOTAL_TICKS.value, to_string(self.totalTicks)),
        )
        buffer = sfix.sfix_createBuffer(pairsLength)
        return sfix.sfix_compose(buffer, "C", pairs)
        ##endregion

    @staticmethod
    def rowToCandle(row: Dict[str, str]) -> "Candle":
        ##region
        datetime_str = f"{row['date']} {row['time']}"
        datetime_obj = datetime.strptime(datetime_str, "%Y-%m-%d %H:%M:%S")
        timestamp = datetime_obj.timestamp()
        return Candle(
            timestamp,
            row.get("date", ""),
            row.get("time", ""),
            float(row.get("open", "0")),
            float(row.get("high", "0")),
            float(row.get("low", "0")),
            float(row.get("close", "0")),
            int(row.get("UpVolume", "0")),
            int(row.get("DownVolume", "0")),
            int(row.get("TotalVolume", "0")),
            int(row.get("UpTicks", "0")),
            int(row.get("DownTicks", "0")),
            int(row.get("TotalTicks", "0")),
        )
        ##endregion
