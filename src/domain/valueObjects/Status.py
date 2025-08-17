from abc import ABC, abstractmethod


class Status(ABC):
    def __init__(self, value: str):
        ##region
        self._value = value
        self._validate()
        ##endregion

    @property
    def value(self) -> str:
        ##region
        return self._value
        ##endregion

    def isValue(self, value:str) -> bool:
        return self._value == value

    @staticmethod
    def isEqual(a: "Status", b: "Status") -> bool:
        ##region
        return a.value == b.value
        ##endregion

    @abstractmethod
    def _validate(self) -> None:
        ##region
        pass
        ##endregion
