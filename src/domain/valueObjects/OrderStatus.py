# from typing import Literal
from domain.valueObjects.Status import Status


class OrderStatus(Status):

    def _validate(self):
        ##region
        values = [
            "pending",
            "new",
            "filled",
            "partially filled",
            "canceled",
        ]
        if self._value not in values:
            raise ValueError("Unexpected OrderStatus value")
        return
        ##endregion
