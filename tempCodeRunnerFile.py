class Vehicle:
    def __init__(self,vehicle_id, model,battery_percentage):
        self.vehicle_id=vehicle_id
        self.model=model
        self.battery_percentage=battery_percentage
v1 = Vehicle("V101", "HYUNDAI ALCAZER", 85)
print(v1.vehicle_id, v1.model, v1.battery_percentage)
