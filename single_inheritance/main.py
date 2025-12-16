print("--- Single Inheritance ---")

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    
    def show_brand(self):
        return f"Brand: {self.brand}"

class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)  
        self.model = model
    
    def car_info(self):
        return f"{self.show_brand()}, Model: {self.model}"

car = Car("Toyota", "Supra")
print(car.car_info())
print("-" * 30)