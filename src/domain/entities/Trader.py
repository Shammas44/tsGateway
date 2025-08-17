from domain.valueObjects.Id import Id


class Trader:
    def __init__(self, id: Id):
        self._id = id

    @property
    def id(self):
        return self._id
