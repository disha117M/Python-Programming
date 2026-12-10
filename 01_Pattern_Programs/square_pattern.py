# Program: Square Star Pattern

# Get the size of the square from the user
n = int(input("Enter a number: "))

# Outer loop controls the rows
for i in range(1, n + 1):

    # Inner loop controls the columns
    for j in range(1, n + 1):
        print("*", end=" ")

    # Move to the next line after each row
    print()

