class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name} from {self.city}, and my power is {self.power}!"

    def save_the_day(self):
        return f"{self.name} uses {self.power} to save the day!"

# Inheritance layer: Sidekick inherits from Superhero
class Sidekick(Superhero):
    def __init__(self, name, power, city, mentor):
        super().__init__(name, power, city)
        self.mentor = mentor

    def introduce(self):
        return f"I'm {self.name}, sidekick to {self.mentor}, and I help protect {self.city}!"

    def save_the_day(self):
        return f"{self.name} assists {self.mentor} with {self.power}!"

# Example usage
if __name__ == "__main__":
    hero = Superhero("Photon", "Light Manipulation", "Metro City")
    sidekick = Sidekick("Spark", "Electric Shock", "Metro City", "Photon")
    print(hero.introduce())
    print(hero.save_the_day())
    print(sidekick.introduce())
    print(sidekick.save_the_day())
