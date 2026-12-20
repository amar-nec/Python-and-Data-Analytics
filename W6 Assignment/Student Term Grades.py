# Amarnath Pohanerkar
# Date - 10-09-2026
# Student Term Grades

# Function to calculate final grade.
def calculate_grade(gradelist):
    return sum(gradelist)/len(gradelist) # this will calculate final grade

# Assignment list that contains designators for the 8 assignments.
assignment_list = ["W1C", "W2H", "W3C", "W4H","W5C", "W6H", "W7C", "Term"]

# Declare grade list to store grades.
grade_list = []

# Declare a String variable to store a Student's name.
student_name = input("Enter Student Name: ")

for assignment in assignment_list:
    # Iterating loop, if user entered value is not numeric for designator, it will keep asking to enter the numeric value for
    # same designator.
    while True:
       try:
           # Asking user to enter the grade.
           grade = int(input(f"Enter Grade for {assignment} "))
       # raising value error if grade is not numeric.
       except ValueError:
           print("Please enter a numeric value for grade.")
       else:
            # adding grades in the grade list.
            grade_list.append(grade)
            # Braking loop if user entered numeric value for the grade.
            break


# Calculating the final grade by calling calculate grade function.
final_grade = calculate_grade(grade_list)

# Creating a dictionary.
assignment_grade = dict(zip(assignment_list,grade_list))

# Printing student name and the grade.
print(f"{student_name} is receiving {final_grade} for the term.")
print("The assignment grades are ",end="")
for i, x in enumerate(grade_list):
    if i == len(grade_list) - 1:
        print(x,end=".")
    else:
        print(f"{x}",end=", ")

#  Look up the grade for the requested assignment.
assignment_designator =  input("\nWhat assignment grade do you want to know? (W1C, W2H, W3C, W4H, W5C, W6H, W7C, Term): ")
requested_grade = assignment_grade.get(assignment_designator)

# Checking Whether user entered valid value for designator.
if requested_grade is None:
    print("The assignment designator is not Valid.")
else:
    print(f"The grade is {requested_grade} for the {assignment_designator}")