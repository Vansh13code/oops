class Vehicle:
    def __init__(self, vehicle_id, model, battery_percentage):
        self.vehicle_id = vehicle_id
        self.model = model
        self.battery_percentage = battery_percentage
        self.__maintenance_status = "AVAILABLE"
        self.__rental_price = 0

    def __eq__(self, other):
        return self.vehicle_id == other.vehicle_id

    def set_battery(self, value):
        if 0 <= value <= 100:
            self.battery_percentage = value
        else:
            print("invalid battery value")

    def get_battery(self):
        return self.battery_percentage

    def get_maintenance_status(self):
        return self.__maintenance_status

    def set_maintenance_status(self, status):
        self.__maintenance_status = status

    def get_rental_price(self):
        return self.__rental_price

    def set_rental_price(self, price):
        if price > 0:
            self.__rental_price = price
        else:
            print("invalid price")

    def get_status(self):
        return self.__maintenance_status


class ElectricCar(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, seating_capacity):
        super().__init__(vehicle_id, model, battery_percentage)
        self.seating_capacity = seating_capacity

    def calculate_trip_cost(self, distance):
        return 5 + (0.5 * distance)


class ElectricScooter(Vehicle):
    def __init__(self, vehicle_id, model, battery_percentage, max_speed_limit):
        super().__init__(vehicle_id, model, battery_percentage)
        self.max_speed_limit = max_speed_limit

    def calculate_trip_cost(self, distance):
        return 1 + (0.15 * distance)


class FleetManager:
    def __init__(self):
        self.fleet = {}

    def add_hub(self, name):
        self.fleet[name] = []

    def add_vehicle(self, hub_name, vehicle):
        if hub_name in self.fleet:

            if vehicle in self.fleet[hub_name]:
                print("Duplicate vehicle ID not allowed")
                return

            self.fleet[hub_name].append(vehicle)
            print("Vehicle added")
        else:
            print("Hub not found")

    def show(self):
        for hub in self.fleet:
            print("Hub:", hub)
            for v in self.fleet[hub]:
                print(v.model)

    def search_by_hub(self, hub_name):
        if hub_name in self.fleet:
            print("Vehicles in", hub_name)
            for v in self.fleet[hub_name]:
                print(v.vehicle_id, v.model, v.battery_percentage)
        else:
            print("Hub not found")

    def search_high_battery(self):
        print("Vehicles with battery > 80%")
        for hub in self.fleet:
            for v in self.fleet[hub]:
                if v.battery_percentage > 80:
                    print(v.vehicle_id, v.model, v.battery_percentage)

    def categorized_view(self):
        cars = []
        scooters = []

        for hub in self.fleet:
            for v in self.fleet[hub]:
                if isinstance(v, ElectricCar):
                    cars.append(v)
                elif isinstance(v, ElectricScooter):
                    scooters.append(v)

        print("\nCars:")
        for c in cars:
            print(c.vehicle_id, c.model)

        print("\nScooters:")
        for s in scooters:
            print(s.vehicle_id, s.model)

    def fleet_analytics(self):
        available = 0
        on_trip = 0
        maintenance = 0

        for hub in self.fleet:
            for v in self.fleet[hub]:
                status = v.get_status()

                if status == "AVAILABLE":
                    available += 1
                elif status == "ON TRIP":
                    on_trip += 1
                elif status == "UNDER MAINTENANCE":
                    maintenance += 1

        print("\nFleet Analytics:")
        print("Available:", available)
        print("On Trip:", on_trip)
        print("Under Maintenance:", maintenance)


# ---------------- TEST ----------------

v1 = Vehicle("V101", "HYUNDAI ALCAZER", 85)
print(v1.vehicle_id, v1.model, v1.battery_percentage)

v1.set_battery(90)
print(v1.get_battery())

v1.set_rental_price(500)
print(v1.get_rental_price())

v1.set_maintenance_status("UNDER MAINTENANCE")
print(v1.get_maintenance_status())

car = ElectricCar("C101", "Tesla Model S", 90, 5)
scooter = ElectricScooter("S101", "Ola S1", 80, 60)

print(car.vehicle_id, car.model, car.seating_capacity)
print(scooter.vehicle_id, scooter.model, scooter.max_speed_limit)

fm = FleetManager()

fm.add_hub("Downtown")
fm.add_hub("Airport")

fm.add_vehicle("Downtown", car)
fm.add_vehicle("Downtown", scooter)

fm.show()

car1 = ElectricCar("C101", "Tesla", 90, 5)
car2 = ElectricCar("C102", "BMW", 80, 4)

fm.add_vehicle("Airport", car1)
fm.add_vehicle("Downtown", car2)


fm.search_by_hub("Downtown")
fm.search_high_battery()


fm.categorized_view()

car.set_maintenance_status("ON TRIP")
scooter.set_maintenance_status("UNDER MAINTENANCE")

fm.fleet_analytics()