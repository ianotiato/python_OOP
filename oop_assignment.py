class Superhero:
    def __init__(self, name, secret_identity, powers, weakness, energy_level=100):
        self.name = name
        self._secret_identity = secret_identity  # Encapsulated attribute
        self.powers = powers if isinstance(powers, list) else [powers]
        self.weakness = weakness
        self.energy_level = energy_level
        self._is_transformed = False  # Private attribute

    def use_power(self, power_index=0):
        if self.energy_level <= 10:
            print(f"{self.name} is too tired to use powers!")
            return False

        if power_index < len(self.powers):
            power = self.powers[power_index]
            print(f"{self.name} uses {power}!")
            self.energy_level -= 15
            return True
        else:
            print(f"{self.name} doesn't have that power!")
            return False

    def transform(self):
        if not self._is_transformed:
            print(f"{self.name} transforms into their superhero form!")
            self._is_transformed = True
            self.energy_level += 20
        else:
            print(f"{self.name} is already transformed!")

    def rest(self):
        print(f"{self.name} is resting...")
        self.energy_level = min(100, self.energy_level + 30)
        if self.energy_level == 100:
            print(f"{self.name} is fully rested!")

    def get_secret_identity(self):
        return self._secret_identity

    def set_secret_identity(self, new_identity):
        print(f"{self.name}'s secret identity is now {new_identity}!")
        self._secret_identity = new_identity

    def __str__(self):
        return f"{self.name} - Powers: {', '.join(self.powers)} | Energy: {self.energy_level}%"


# Inherited class with additional functionality
class ElementalSuperhero(Superhero):
    def __init__(self, name, secret_identity, powers, weakness, element, energy_level=100):
        super().__init__(name, secret_identity, powers, weakness, energy_level)
        self.element = element

    # Override the use_power method
    def use_power(self, power_index=0):
        if self.energy_level <= 10:
            print(f"{self.name} is too tired to use {self.element} powers!")
            return False

        if power_index < len(self.powers):
            power = self.powers[power_index]
            print(f"{self.name} uses {self.element} {power}!")
            self.energy_level -= 12  # Elemental heroes use less energy
            return True
        else:
            print(f"{self.name} doesn't have that power!")
            return False

    # New method specific to ElementalSuperhero
    def elemental_blast(self):
        if self.energy_level >= 25:
            print(f"{self.name} unleashes a massive {self.element} blast!")
            self.energy_level -= 25
            return True
        else:
            print(f"{self.name} doesn't have enough energy for an elemental blast!")
            return False



     class Vehicle:
    def __init__(self, name, speed, capacity):
        self.name = name
        self.speed = speed
        self.capacity = capacity
    
    def move(self):
        pass  # To be implemented by subclasses
    
    def __str__(self):
        return f"{self.name} - Speed: {self.speed} | Capacity: {self.capacity} people"


class Car(Vehicle):
    def __init__(self, name, speed, capacity, fuel_type):
        super().__init__(name, speed, capacity)
        self.fuel_type = fuel_type
    
    def move(self):
        return f"🚗 {self.name} is driving on the road at {self.speed} km/h!"
    
    def honk(self):
        return "Honk! Honk!"


class Plane(Vehicle):
    def __init__(self, name, speed, capacity, wingspan):
        super().__init__(name, speed, capacity)
        self.wingspan = wingspan
    
    def move(self):
        return f"✈️ {self.name} is flying through the air at {self.speed} km/h!"
    
    def take_off(self):
        return "The plane is taking off!"


class Boat(Vehicle):
    def __init__(self, name, speed, capacity, draft):
        super().__init__(name, speed, capacity)
        self.draft = draft
    
    def move(self):
        return f"⛵ {self.name} is sailing on water at {self.speed} knots!"
    
    def anchor(self):
        return "Dropping anchor!"


# Demonstrating polymorphism
def test_vehicles():
    vehicles = [
        Car("Toyota Camry", 120, 5, "Gasoline"),
        Plane("Boeing 747", 900, 416, 68.5),
        Boat("Sunseeker Predator", 45, 10, 1.8)
    ]
    
    for vehicle in vehicles:
        print(vehicle.move())


if __name__ == "__main__":
    # Test the Superhero classes
    print("=== SUPERHERO DEMONSTRATION ===")
    flash = Superhero("The Flash", "Barry Allen", ["Super speed", "Time travel"], "Cold temperatures")
    print(flash)
    flash.use_power()
    flash.transform()
    print(flash)
    
    print("\n")
    
    aquaman = ElementalSuperhero("Aquaman", "Arthur Curry", ["Water control", "Telepathy with sea life"], "Dehydration", "Water")
    print(aquaman)
    aquaman.use_power()
    aquaman.elemental_blast()
    print(aquaman)
    
    print("\n\n=== POLYMORPHISM DEMONSTRATION ===")
    test_vehicles()       