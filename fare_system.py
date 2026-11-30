from abc import ABC, abstractmethod


class Vehicle(ABC):
    def __init__(self, fare, milage):
        self.__fare = fare
        self.__milage = milage

    @abstractmethod
    def getfare(self):
        pass

    @abstractmethod
    def setfare(self, fare):
        pass

    @abstractmethod
    def getmilage(self):
        pass

    @abstractmethod
    def setmilage(self, milage):
        pass


class Jeepney(Vehicle):
    def __init__(self, fare, milage):
        super().__init__(fare, milage)

    def getfare(self):
        return self._Vehicle__fare

    def setfare(self, fare):
        self._Vehicle__fare = fare

    def getmilage(self):
        return self._Vehicle__milage

    def setmilage(self, milage):
        self._Vehicle__milage = milage
