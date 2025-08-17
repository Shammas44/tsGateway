import uuid


class Id:

    def __init__(self, id: str):
        self.__value = id
        self.validate()

    @property
    def value(self):
        return self.__value

    @staticmethod
    def randomId():
        return Id(str(uuid.uuid4()))

    @staticmethod
    def isEqual(a: "Id", b: "Id"):
        return a.value == b.value

    def validate(self):
        if self.value == "":
            raise ValueError("Unexpected empty string")
        if self.value == None:
            raise ValueError("Unexpected None value")
