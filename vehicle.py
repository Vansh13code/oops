from abc import ABC,abstractmethod
class Vehicle(ABC):
    def __init__(self,vehicle_id, model,battery_percentage,):
        self.vehicle_id=vehicle_id
        self.model=model
        self.battery_percentage=battery_percentage
        self.__maintenance_status="AVAILABLE"
        self.__rental_price=0
        @abstractmethod
        def calculate_trip_cost (self,distance):
            pass   
    def set_battery(self,value):
        if 0<=value<=100:
            self.battery_percentage=value
        else:
            print("inavalid status of battery")
    def get_battery(self):
        return self.battery_percentage
    def get_maintance_status(self):
        return self.__maintenance_status
    
    def set_maintance_status(self,status):
        self.__maintenance_status=status
    def get_rental_price(self):
        return self.__rental_price
    def set_rental_price(self,price):
        if(price>0):
            self.__rental_price=price
        else:
            print("inavild pricee")
class ElectricCar(Vehicle):
    def __init__(self,vehicle_id, model,battery_percentage,seating_capacity):
        super().__init__(vehicle_id, model,battery_percentage)
        self.seating_capacity=seating_capacity
    def calculate_trip_cost(self, distance):
        return 5 + (0.5 * distance)

class ElectricScooter(Vehicle):
    def __init__(self,vehicle_id, model,battery_percentage,max_speed_limit):
        super().__init__(vehicle_id, model,battery_percentage)
        self.max_speed_limit=max_speed_limit
    def calculate_trip_cost(self, distance):
        return 1 + (0.15 * distance)

     
    
        
    
    
v1 = Vehicle("V101", "HYUNDAI ALCAZER", 85)
print(v1.vehicle_id, v1.model, v1.battery_percentage)
v1.set_battery(90)
print(v1.get_battery())

v1.set_rental_price(500)
print(v1.get_rental_price())

v1.set_maintance_status("UNDER MAINTENANCE")
print(v1.get_maintance_status())

car = ElectricCar("C101", "Tesla Model S", 90, 5)
scooter = ElectricScooter("S101", "Ola S1", 80, 60)

print(car.vehicle_id, car.model, car.seating_capacity)
print(scooter.vehicle_id, scooter.model, scooter.max_speed_limit)


vehicles = [car, scooter]

for v in vehicles:
    print(v.calculate_trip_cost(10))