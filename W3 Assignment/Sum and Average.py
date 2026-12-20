# Amarnath Pohanerkar
# Date - 09-15-2026
# Program To print total sum of grades and their average.

# Initialization of variables.
gradeSum = 0
gradeAvg = 0.0
counter = 0
grade = 0

# Implementing while loop. It keeps executing until the user enters 999.
while grade != 999:
    # Counter Increment by 1.
    counter += 1
    # User enters the grade.
    grade = int(input("Enter your grade: "))
    # Checking condition to calculate the grade of sum only if user did not enter 999.
    if grade != 999:
        # Printing the User grade.
          print("Grade",counter,"is",grade)
        # Total sum of grades.
          gradeSum += grade

# Printing total sum of grades.
print("The sum of the grades is",gradeSum)

# Calculating the Average of grades.
gradeAvg = gradeSum/(counter -1) # Reducing the value of counter by 1 as it increments when user enters 999.

# Printing the average of grades.
print("The average of the grades is",gradeAvg)