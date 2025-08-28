# Base class
class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self.power = power
        self.origin = origin

    def introduce(self):
        print(f"I am {self.name} from {self.origin}, and I have the power of {self.power}!")

    def use_power(self):
        print(f"{self.name} uses {self.power}!")

# Subclass with inheritance
class FlyingSuperhero(Superhero):
    def __init__(self, name, power, origin, flight_speed):
        super().__init__(name, power, origin)
        self.__flight_speed = flight_speed  # Encapsulated attribute

    def fly(self):
        print(f"{self.name} is flying at {self.__flight_speed} km/h!")

    # Encapsulation: getter method
    def get_flight_speed(self):
        return self.__flight_speed

# Create objects
hero1 = Superhero("Bolt", "Super Speed", "Earth")
hero2 = FlyingSuperhero("SkyWing", "Wind Control", "Sky Realm", 500)

# Use methods
hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
hero2.fly()
print(f"{hero2.name}'s flight speed is {hero2.get_flight_speed()} km/h")
