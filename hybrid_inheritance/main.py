print("--- Hybrid Inheritance ---")
class Person:
    """Parent Class"""
    def __init__(self, name):
        self.name = name
    
    def introduce(self):
        return f"My name is {self.name}."


class Athlete(Person):

    def sports(self):
        return f"{self.name} is an anthlete."

class Artist(Person):
    def art(self):
        return f"{self.name} is an artist."

class Scholar:
    def study_field(self):
        return "Studies infromation system"

class Multitalented(Athlete, Artist, Scholar):
    def skills(self):
        return f"{self.introduce()} {self.sports()} {self.art()} {self.study_field()}"


person = Multitalented("Juan")
print(person.skills())
print("_" * 30)