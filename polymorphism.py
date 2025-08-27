# vehicles.py

class Vehicle:
    """Optional base class to show a common idea."""
    def move(self):
        # A base version (not used directly). Child classes will override this.
        print("Moving...")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying")

class Boat(Vehicle):
    def move(self):
        print("⛵ Sailing")

class Bicycle(Vehicle):
    def move(self):
        print("🚴 Pedaling")

def start_journey(vehicles):
    """Takes a list of ANY vehicles and calls move() on each."""
    for v in vehicles:
        v.move()  # same call, different results depending on the object

if __name__ == "__main__":
    car = Car()
    plane = Plane()
    boat = Boat()
    bike = Bicycle()

    # Put them all together and start the journey!
    fleet = [car, plane, boat, bike]
    start_journey(fleet)
