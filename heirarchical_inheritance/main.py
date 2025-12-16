print("--- Heirarchical Inheritance ---")

class Employee:
    def __init__(self, name):
        self.name = name
    
    def work(self):
        return f"{self.name} is working."

class Manager(Employee):
    def manage(self):
        return f"{self.name} is managing the team."

class Engineer(Employee):
    def develop(self):
        return f"{self.name} is developing software."

class Intern(Employee):
    def learn(self):
        return f"{self.name} is learning new skills."

manager = Manager("Anna")
engineer = Engineer("Mark")
intern = Intern("Vince")

print(manager.work())
print(manager.manage())
print(engineer.work())
print(engineer.work())
print(intern.work())
print(intern.work())
print("-" * 30)