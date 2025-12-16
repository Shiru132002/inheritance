print("--- Multilevel Inheritance ---")
class Device:
    def power_on(self):
        return "power on"

class Computer(Device):
    def process_data(self):
        return "process data"

class Laptop(Computer):
    def work(self):
        return f"A Laptop {self.power_on()} and {self.process_data()} to complete task."

laptop = Laptop()
print(laptop.work())
print("-" * 30)