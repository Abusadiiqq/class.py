# Activity 1: Design Your Own Class - Superhero

class Superhero:
    """
    Represents a Superhero with various attributes and abilities.
    """

    def __init__(self, name, alias, power, weakness, cape=False):
        """
        Initializes a new Superhero object.

        Args:
            name (str): The superhero's real name.
            alias (str): The superhero's alias/codename.
            power (str): The superhero's primary superpower.
            weakness (str): The superhero's main weakness.
            cape (bool, optional): Whether the superhero wears a cape. Defaults to False.
        """
        self.name = name
        self.alias = alias
        self.power = power
        self.weakness = weakness
        self.cape = cape
        self.health = 100  # Initial health

    def use_power(self):
        """
        Simulates the superhero using their power.
        """
        print(f"{self.alias} uses their {self.power}!")

    def take_damage(self, damage):
        """
        Simulates the superhero taking damage.

        Args:
            damage (int): The amount of damage taken.
        """
        self.health -= damage
        print(f"{self.alias} takes {damage} damage. Health: {self.health}")
        if self.health <= 0:
            print(f"{self.alias} has been defeated!")

    def is_defeated(self):
        """
        Checks if the superhero is defeated.

        Returns:
            bool: True if defeated, False otherwise.
        """
        return self.health <= 0

    def __str__(self):
        """
        Returns a string representation of the superhero.
        """
        cape_status = "with a cape" if self.cape else "without a cape"
        return f"Superhero: {self.name} ({self.alias}), Power: {self.power}, Weakness: {self.weakness}, {cape_status}, Health: {self.health}"


# Inheritance: Create a subclass for a Flying Superhero

class FlyingSuperhero(Superhero):
    """
    Represents a Superhero who can fly.  Inherits from Superhero.
    """

    def __init__(self, name, alias, power, weakness, max_altitude):
        """
        Initializes a new FlyingSuperhero object.

        Args:
            name (str): The superhero's real name.
            alias (str): The superhero's alias/codename.
            power (str): The superhero's primary superpower.
            weakness (str): The superhero's main weakness.
            max_altitude (int): The maximum altitude the superhero can fly.
        """
        super().__init__(name, alias, power, weakness, cape=True) # Flying superheroes often have capes
        self.max_altitude = max_altitude

    def fly(self, altitude):
        """
        Simulates the superhero flying.

        Args:
            altitude (int): The desired altitude.
        """
        if altitude <= self.max_altitude:
            print(f"{self.alias} is flying at {altitude} meters!")
        else:
            print(f"{self.alias} cannot fly that high! Maximum altitude: {self.max_altitude} meters.")

    def __str__(self):
         return super().__str__() + f", Max Altitude: {self.max_altitude} meters"


# Example Usage of Superhero Classes
if __name__ == "__main__":
    superman = FlyingSuperhero("Clark Kent", "Superman", "Flight & Super Strength", "Kryptonite", 10000)
    batman = Superhero("Bruce Wayne", "Batman", "Intelligence & Gadgets", "No superpowers")

    print(superman)
    print(batman)

    superman.fly(5000)
    batman.use_power()

    superman.take_damage(20)
    batman.take_damage(50)

    superman.fly(12000) # Exceeds max altitude

    print(superman)
    print(batman)



# Activity 2: Polymorphism Challenge - Animals and the move() method

class Animal:
    """
    Base class for animals.
    """
    def __init__(self, name):
        self.name = name

    def move(self):
        """
        Abstract method for moving.  To be overridden by subclasses.
        """
        print("Generic animal movement.")


class Dog(Animal):
    """
    Represents a Dog.
    """
    def move(self):
        print("Running and barking!")


class Bird(Animal):
    """
    Represents a Bird.
    """
    def move(self):
        print("Flying through the air!")


class Fish(Animal):
    """
    Represents a Fish.
    """
    def move(self):
        print("Swimming in the water!")


# Example Usage of Polymorphic Animals

if __name__ == "__main__":  # Using the same if __name__ block to keep everything self-contained

    animals = [Dog("Buddy"), Bird("Tweety"), Fish("Nemo")]

    for animal in animals:
        print(f"{animal.name}: ", end="")