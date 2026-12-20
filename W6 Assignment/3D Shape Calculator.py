# Amarnath Pohanerkar
# Date - 10-10-2026
# 3D Shape Calculator Computes volume and surface area for a sphere, cylinder, or cone.

# importing math module
import math

# ---------- Formula functions (one per shape, per formula) ----------
# function to calculate sphere volume
def sphere_volume(radius):
    return (4 / 3) * math.pi * radius ** 3

# function to calculate area of sphere surface.
def sphere_surface_area(radius):
    return 4 * math.pi * radius ** 2

# function to calculate volume of a cylinder.
def cylinder_volume(radius, height):
    return math.pi * radius ** 2 * height

# function to calculate surface area of cylinder.
def cylinder_surface_area(radius, height):
    return 2 * math.pi * radius * (radius + height)

# function to calculate volume of cone.
def cone_volume(radius, height):
    return (1 / 3) * math.pi * radius ** 2 * height

# function to calculate area of cone surface.
def cone_surface_area(radius, height):
    slant = math.sqrt(radius ** 2 + height ** 2)
    return math.pi * radius * (radius + slant)


# ---------- Input functions ----------

def get_dimension(prompt):
    # Keep asking for ONE dimension until a positive number is entered.
    while True:
        try:
            value = float(input(prompt))
            if value <= 0:
                print("Please enter a number greater than 0.")
                continue
            return value
        except ValueError:
            print("Invalid entry. Please enter a numeric value.")

# Function to prompt get dimension for sphere.
def get_sphere_dimensions():
    radius = get_dimension("Enter the radius of the sphere: ")
    return radius

# Function to prompt get dimension for cylinder.
def get_cylinder_dimensions():
    radius = get_dimension("Enter the radius of the cylinder: ")
    height = get_dimension("Enter the height of the cylinder: ")
    return radius, height

# Function to prompt get dimension for cone.
def get_cone_dimensions():
    radius = get_dimension("Enter the radius of the cone: ")
    height = get_dimension("Enter the height of the cone: ")
    return radius, height


# ---------- Main program ----------
print("3D Shape Calculator")
print("Shapes available: sphere, cylinder, cone")
print("Type 'exit' to quit.\n")
# While loop to keep asking user prompt for the shape unless enter the exit.
while True:
    shape = input("Enter the shape type: ")
    if shape == "exit":
        print("You entered exit..")
        break
    elif shape == "sphere":
        radius = get_sphere_dimensions()
        print(f"Volume:       {sphere_volume(radius):.2f}")
        print(f"Surface area: {sphere_surface_area(radius):.2f}\n")
    elif shape == "cylinder":
        radius, height = get_cylinder_dimensions()
        print(f"Volume:       {cylinder_volume(radius, height):.2f}")
        print(f"Surface area: {cylinder_surface_area(radius, height):.2f}\n")
    elif shape == "cone":
        radius, height = get_cone_dimensions()
        print(f"Volume:       {cone_volume(radius, height):.2f}")
        print(f"Surface area: {cone_surface_area(radius, height):.2f}\n")
    else:
        print("Unknown shape. Please enter sphere, cylinder, cone, or exit.\n")

