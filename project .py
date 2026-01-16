class Vehicle:
    def __init__(self, brand, speed, fuel):
        self.brand = brand
        self.speed = speed
        self.fuel = fuel

    def start(self):
        print("Vehicle started")

    def stop(self):
        print("Vehicle stopped")

    def refuel(self, amount):
        self.fuel += amount
        print(f"Refueled {amount} liters. Current fuel: {self.fuel}")

class Car(Vehicle):
    def __init__(self, brand, speed, fuel, doors):
        super().__init__(brand, speed, fuel)
        self.doors = doors

    def start(self):
        print(f"{self.brand} car engine roaring...")

class Bike(Vehicle):
    def __init__(self, brand, speed, fuel, bike_type):
        super().__init__(brand, speed, fuel)
        self.bike_type = bike_type

    def start(self):
        print(f"{self.brand} {self.bike_type} bike zooming...")

class Truck(Vehicle):
    def __init__(self, brand, speed, fuel, capacity):
        super().__init__(brand, speed, fuel)
        self.capacity = capacity

    def start(self):
        print(f"{self.brand} truck hauling {self.capacity} tons...")

# Testing
car = Car("Toyota", 180, 50, 4)
bike = Bike("Yamaha", 120, 15, "sports")
truck = Truck("Volvo", 100, 200, 20)

car.start()
bike.start()
truck.start()

    