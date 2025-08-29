# Parent Class
class Smartphone:
    def __init__(self, brand, model, battery=100):
        self.brand = brand
        self.model = model
        self.__battery = battery   # private (encapsulation)

    def use(self, amount):
        """Simulate using the phone and draining battery"""
        if amount <= self.__battery:
            self.__battery -= amount
            print(f"{self.model} used {amount}% battery.")
        else:
            print("Not enough battery!")

    def charge(self, amount):
        """Charge the phone"""
        self.__battery = min(100, self.__battery + amount)
        print(f"{self.model} charged. Battery now at {self.__battery}%.")

    def get_battery(self):
        """Encapsulated getter method"""
        return self.__battery


# Child Class (Inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery=100, gpu="Adreno"):
        super().__init__(brand, model, battery)
        self.gpu = gpu

    def game(self):
        """Unique method for GamingPhone"""
        print(f"{self.model} is running a high-performance game on {self.gpu} GPU!")
        self.use(20)   # Using parent’s method


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S22")
gaming_phone = GamingPhone("Asus", "ROG Phone 7", gpu="NVIDIA RTX Mobile")

phone1.use(30)
print("Battery left:", phone1.get_battery(), "%")

gaming_phone.game()
print("Battery left:", gaming_phone.get_battery(), "%")
