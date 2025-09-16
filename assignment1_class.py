# Assignment 1: Design Your Own Class

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self._storage = storage   # Encapsulation
        self.battery = battery

    def call(self, contact):
        print(f"{self.brand} {self.model} is calling {contact}... ")

    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        print(f"Battery charged to {self.battery}% ")

    def get_storage(self):   # Encapsulation getter
        return f"Storage available: {self._storage}GB"

# Child class (Inheritance)


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, refresh_rate):
        super().__init__(brand, model, storage, battery)
        self.refresh_rate = refresh_rate

    def play_game(self, game):
        print(
            f"Playing {game} on {self.brand} {self.model} at {self.refresh_rate}Hz 🎮")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S22", 128, 85)
phone2 = GamingPhone("Asus", "ROG Phone 6", 256, 70, 144)

# Use methods
phone1.call("Alice")
phone1.charge(10)
print(phone1.get_storage())

phone2.call("Bob")
phone2.play_game("PUBG Mobile")
phone2.charge(50)
print(phone2.get_storage())
