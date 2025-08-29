# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"


# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call parent constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    # Method to simulate using storage
    def install_app(self, app_size):
        if app_size <= self.storage:
            self.storage -= app_size
            print(f"App installed! Remaining storage: {self.storage}GB")
        else:
            print("Not enough storage!")

    # Method to simulate charging
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"Battery charged to {self.battery}%")

    # Overriding method
    def device_info(self):
        return f"{self.brand} {self.model} | Storage: {self.storage}GB | Battery: {self.battery}%"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 128, 60)
phone2 = Smartphone("Apple", "iPhone 15", 256, 85)

print(phone1.device_info())
phone1.install_app(20)
phone1.charge(25)

print(phone2.device_info())



class Vehicle:
    def move(self):
        pass   # base method (to be overridden)


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Using polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
