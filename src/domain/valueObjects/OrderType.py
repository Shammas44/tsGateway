from domain.valueObjects.Status import Status


class OrderType(Status):

    def _validate(self):
        ##region
        values = [
            "market",
        ]
        if self._value not in values:
            raise ValueError("Unexpected OrderStatus value")
        return
        ##endregion
