from typing import Literal
from domain.valueObjects.Status import Status


class OrderSide(Status):

    def _validate(self):
        ##region
        sides = ["Sell", "Buy"]
        if self._value not in sides:
            raise ValueError("Unexpected OrderSide value")
        return
        ##endregion
