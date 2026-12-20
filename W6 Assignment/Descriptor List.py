# Amarnath Pohanerkar
# Date - 10-08-2026
# Create a descriptor list with dictionary.
# Collect personal information and store it in a list then make it dictionary.
# Initialize the descriptor list and create an empty data value list.

descriptors = ["surname","givenname","city","age","phonenumber","zipcode"]
value_list = []

# Gather a value for each descriptor.
for descriptor in descriptors:
    value = input(f'Enter your {descriptor} : ')
    value_list.append(value)

# Create the dictionary using zip.
personal_data = dict(zip(descriptors,value_list))

# Print the dictionary
print("\n Information about personal data")
print(personal_data)

# Ask the user which data item they want to retrieve.
requested_information = input("Enter the descriptor, What do you want the personal data for: ")
requested_information = requested_information.strip().lower()

# Retrieve the value using get.
requested_value = personal_data.get(requested_information)

if requested_value is None:
    print("Please enter a valid value")
else:
    print(f'Your requested descriptor is {requested_information} :- {requested_value}')

# update the value of descriptor
descriptor_value = input("Enter the descriptor, What do you want to update the data for: ")
updated_value = input("Enter the value to update: ")
updated_value = updated_value.strip().lower()

personal_data.update({descriptor_value:updated_value})

# Print the updated dictionary.
print("\n Your updated information:")
print(personal_data)


