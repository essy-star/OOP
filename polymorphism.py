class vehicle:
    def move(self):
        pass


class car(vehicle):
    def move(self):
        print("driving")


class plane(vehicle):
    def move(self):
        print("flying")


class ship(vehicle):
    def move(self):
        print("sailing")


# Create objects
vehicles = [car(), plane(), ship()]

# Demonstrate polymorphism
for v in vehicles:
    v.move()
