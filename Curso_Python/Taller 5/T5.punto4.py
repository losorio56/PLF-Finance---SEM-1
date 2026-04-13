# EXERCISE 4: Sum of Maximum and Minimum Values
print("Sum of Maximum and Minimum Values")

quantityNumbers = int(input("Enter the amount of positive numbers: "))

number = float(input("Enter value 1: "))
maximum = number
minimum = number

for i in range(2, quantityNumbers + 1):
    number = float(input(f"Enter value {i}: "))
    if number > maximum:
        maximum = number
    if number < minimum:
        minimum = number

sum_values = maximum + minimum

print("The maximum value is:", int(maximum))
print("The minimum value is:", int(minimum))
print("The sum of maximum and minimum is:", int(sum_values))
