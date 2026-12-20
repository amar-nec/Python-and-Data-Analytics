# Amarnath Pohanerkar
# Date - 10-16-2026
# Program to print automobile description.

# Define Automobile Class.
class Automobile:
    # Define init method for automobile parameters.
    def __init__(self, VIN,make,model,year,MSRP,delivery_charge):

        self.VIN = VIN
        self.make = make
        self.model = model
        self.year = year
        self.MSRP = MSRP
        self.delivery_charge = delivery_charge

    # Define delivery charge method to calculate delivery charge.
    def calculate_delivery_charge(self):
        return self.MSRP * 0.5

    # Define method to print Automobile Description.
    def print_automobile_data(self):
        print("......Automobile Description.......")
        print(f'VIN: {self.VIN}')
        print(f'make: {self.make}')
        print(f'model: {self.model}')
        print(f'year: {self.year}')
        print(f'MSRP: {self.MSRP}')
        print(f'delivery_charge: {self.delivery_charge}')
        print(f'Total charge: {self.delivery_charge+ self.MSRP}')


# Accepting data for VIN from User.
vin = input("Enter VIN: ")
# Accepting data for Make from User.
make = input("Enter make: ")
# Accepting data for Model from User.
model = input("Enter model: ")

# Accepting data for year from User with exception handling to make sure program will not proceed unless user enters valid numeric
# value for year.
while True:
    try:
        year = int(input("Enter year: "))
        break
    except ValueError:
        print("Please enter a valid year in numeric")

#  Accepting data for MSRP from User with exception handling to make sure program will not proceed unless user enters valid numeric
#  value for MSRP.
while True:
    try:
        MSRP = int(input("Enter MSRP: "))
        break
    except ValueError:
        print("Please enter a valid MSRP in numeric")

# Calculate delivery charge
# Create a temporary object with a placeholder delivery charge
automobile = Automobile(vin,make,model,year,MSRP,0.0)

# Calling delivery charge method.
delivery_charge = automobile.calculate_delivery_charge()

# Create the final object using the calculated delivery charge
automobile = Automobile(vin,make,model,year,MSRP,delivery_charge)

# Display Automobile Information.
automobile.print_automobile_data()




