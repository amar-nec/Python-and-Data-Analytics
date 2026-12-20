# Amarnath Pohanerkar
# Date - 11-01-2026
# Vehicle classes with inheritance

# Declaration of variable to display asterisk.
STAR_COUNT = 20

# Custom exception raised when vehicle data is not valid.
class InvalidVehicleDataError(Exception):
    pass

# Superclass holding the data common to every vehicle.
class Vehicle:

    def __init__(self, make, model_year, vin, msrp, delivery_charge):
        self.make = make
        self.model_year = model_year
        self.vin = vin
        self.msrp = msrp
        self.delivery_charge = delivery_charge

# Print the common vehicle data in an attractive format.
    def print_vehicle(self):
        total = self.msrp + self.delivery_charge
        print(f"  Make:             {self.make}")
        print(f"  Model Year:       {self.model_year}")
        print(f"  VIN:              {self.vin}")
        print(f"  MSRP:             ${self.msrp:,.2f}")
        print(f"  Delivery Charge:  ${self.delivery_charge:,.2f}")
        print(f"  Total Cost:       ${total:,.2f}")

# Child class inheriting parent class Vehicle.
class Automobile(Vehicle):
    VALID_SEATS = range(2, 9)  # 2 through 8

    def __init__(self, make, model_year, vin, msrp, delivery_charge, seats):
        super().__init__(make, model_year, vin, msrp, delivery_charge)
        if seats not in self.VALID_SEATS:
            raise InvalidVehicleDataError("Automobiles must have 2 to 8 seats.")
        self.seats = seats

    def print_vehicle(self):
        print("*" * STAR_COUNT + " Automobile " + "*" * STAR_COUNT)
        super().print_vehicle()
        print(f"  Number of Seats:  {self.seats}")
        print()

# Child class inheriting parent class Vehicle.
class Motorcycle(Vehicle):
    VALID_TYPES = ("cruiser", "sport", "touring", "adventure")

    def __init__(self, make, model_year, vin, msrp, delivery_charge,
                 wheels, bike_type):
        super().__init__(make, model_year, vin, msrp, delivery_charge)
        if bike_type.lower() not in self.VALID_TYPES:
            raise InvalidVehicleDataError(
                "Motorcycle type must be cruiser, sport, touring, or adventure.")
        self.wheels = wheels
        self.bike_type = bike_type.lower()

    def print_vehicle(self):
        print("*" * STAR_COUNT + " Motorcycle " + "*" * STAR_COUNT)
        super().print_vehicle()
        print(f"  Number of Wheels: {self.wheels}")
        print(f"  Type:             {self.bike_type.title()}")
        print()

# Child class inheriting parent class Vehicle.
class Truck(Vehicle):
    VALID_BED_LENGTHS = (68, 77, 96)
    VALID_WHEELS = (4, 6)

    def __init__(self, make, model_year, vin, msrp, delivery_charge,
                 bed_length, wheels):
        super().__init__(make, model_year, vin, msrp, delivery_charge)
        if bed_length not in self.VALID_BED_LENGTHS:
            raise InvalidVehicleDataError("Bed length must be 68, 77, or 96 inches.")
        if wheels not in self.VALID_WHEELS:
            raise InvalidVehicleDataError("Trucks must have 4 or 6 wheels.")
        self.bed_length = bed_length
        self.wheels = wheels

    def print_vehicle(self):
        print("*" * STAR_COUNT + " Truck " + "*" * STAR_COUNT)
        super().print_vehicle()
        print(f"  Bed Length:       {self.bed_length}\"")
        print(f"  Number of Wheels: {self.wheels}")
        print()

# Prompt for the data shared by all vehicles.
def get_common_data():
    make = input("  Make: ")
    model_year = int(input("  Model year: "))
    vin = input("  VIN: ")
    msrp = float(input("  MSRP: "))
    delivery = float(input("  Delivery charge: "))
    return make, model_year, vin, msrp, delivery



# Gather all data for each vehicle first
print("--- Automobile ---")
auto_common = get_common_data()
seats = int(input("  Number of seats (2-8): "))

print("\n--- Motorcycle ---")
moto_common = get_common_data()
moto_wheels = int(input("  Number of wheels: "))
moto_type = input("  Type (cruiser, sport, touring, adventure): ")

print("\n--- Truck ---")
truck_common = get_common_data()
bed_length = int(input("  Bed length in inches (68, 77, 96): "))
truck_wheels = int(input("  Number of wheels (4 or 6): "))

# Create the objects
auto = Automobile(*auto_common, seats)
moto = Motorcycle(*moto_common, moto_wheels, moto_type)
truck = Truck(*truck_common, bed_length, truck_wheels)

# Print each object's data using its own print method
print("\n")
auto.print_vehicle()
moto.print_vehicle()
truck.print_vehicle()


