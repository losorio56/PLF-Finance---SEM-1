# EXERCISE 8: Temperature Analysis

print("Daily Temperature Analysis in a Month (30 days)")

temperatures = []
daysCount = 30
total = 0

for i in range(1, daysCount + 1):
    temp = float(input(f"Enter the temperature of day {i}: "))
    temperatures.append(temp)
    total += temp

average = total / daysCount

maximum = temperatures[0]
minimum = temperatures[0]
aboveAverage = 0
belowAverage = 0

for temp in temperatures:
    if temp > average:
        aboveAverage += 1
    if temp < average:
        belowAverage += 1
    if temp > maximum:
        maximum = temp
    if temp < minimum:
        minimum = temp

print("Monthly average temperature:", average)
print("Number of days above average:", aboveAverage)
print("Number of days below average:", belowAverage)
print("Maximum temperature recorded:", maximum)
print("Minimum temperature recorded:", minimum)
