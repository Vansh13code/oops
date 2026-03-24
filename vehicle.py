class Vehicle:
    def __init__(self,vehicle_id, model,battery_percentage,):
        self.vehicle_id=vehicle_id
        self.model=model
        self.battery_percentage=battery_percentage
        self.__maintenance_status="AVAILABLE"
        self.__rental_price=0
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
    
    
    
v1 = Vehicle("V101", "HYUNDAI ALCAZER", 85)
print(v1.vehicle_id, v1.model, v1.battery_percentage)
v1.set_battery(90)
print(v1.get_battery())

v1.set_rental_price(500)
print(v1.get_rental_price())

v1.set_maintance_status("UNDER MAINTENANCE")
print(v1.get_maintance_status())