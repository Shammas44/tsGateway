from domain.valueObjects.Status import Status


class Currency(Status):

    def _validate(self):
        ##region
        values = ["BTC"]
        if self._value not in values:
            raise ValueError(f"Unexpected Currency value '{self._value}'")
        return
        ##endregion
