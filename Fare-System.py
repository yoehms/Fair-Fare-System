# CS3 Pair Assessment: Fare System
# Authors: (Bern Ernest L. LAusa)
# Section: (Cesium)
from abc import ABC, abstractmethod

class Vehicle(ABC):
    """Abstract base class for every public vehicle."""
  
    def __init__(self, plate_number, capacity):
        self.__plate_number = plate_number
        self.__capacity = capacity

    def get_plate_number(self):
        return self.__plate_number

    def set_plate_number(self, plate_number):
        if plate_number != "":
            self.__plate_number = plate_number
        else:
            print("Set a Valid Plate Number") 
   
    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity):
        if isinstance(capacity, int) and capacity > 0:
            self.__capacity = capacity
        else:
            print("Invalid capacity.")
  
    @abstractmethod
    def compute_fare(self, distance_km):
        pass
    @abstractmethod
    def describe(self):
        pass
  
# ===== Jeepney class (Developer A) =====
# ===== Tricycle class (Developer B) =====
class Tricycle(Vehicle):
    """ Represents a Tricycle vehicle."""
  
    def __init__(self, plate_number, capacity, barangay):
        super().__init__(plate_number, capacity)
        self.__barangay = barangay
    
    def get_barangay(self):
        return self.__barangay
    
    def set_barangay(self, new_barangay):
        if new_barangay != "":
            self.__barangay = new_barangay 
        else:
            print("Set a Valid Barangay")

    def compute_fare(self, distance_km):
        if distance_km <= 2:
            return 20.00
        else:
            return 20.00 + (distance_km - 2) * 5.00

    def describe(self):
        print(f"Tricycle {self.get_plate_number()} | Barangay: {self.get_barangay()} | Seats: {self.get_capacity()}")
        
# ===== Test code (Part 6 only) =====
