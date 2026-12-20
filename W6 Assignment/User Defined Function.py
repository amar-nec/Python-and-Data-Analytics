# Amarnath Pohanerkar
# Date - 10-07-2026
# Program To call User Defined function and convert original string into Upper cases by removing any leading or trailing spaces.
# Declaration of User Defined function with String as a parameter.
def getString(originalString):
    # Printing length of string using builtin function len.
    print(f'Length of String {len(originalString)}')
    # Removing any leading or trailing spaces in string.
    newstr = originalString.strip()
    # Converting original String to upper Case.
    newstri = newstr.upper()
    # Printing Converted String.
    print(f'{originalString} has been converted to {newstri}')

# Executing While loop to accept input as a String from user.
while True:
    # Asking User to enter a String.
    enterString = input("Enter a String: ")
    # Checking condition whether String is exit or not.
    if enterString != "exit":
        # If User entered string is not exit then calling user defined function.
        getString(enterString)
    else:
        # If user entered string is exit then ending the loop.
        break



