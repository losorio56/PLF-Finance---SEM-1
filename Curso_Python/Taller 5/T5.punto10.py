# EXERCISE 10: Prime Numbers Calculation up to M
print("Prime Numbers Calculation up to M")

m = int(input("Enter a positive integer: "))
primeCount = 0
primes = []
total = 0

for n in range(1, m + 1):
    divisors = 0

    for i in range(1, n + 1):
        modulo = n % i
        if modulo == 0:
            divisors += 1
    if divisors == 2:
        primeCount += 1
        total += n
        primes.append(n)
        print(f"Prime #{primeCount}: {n}")

print(f"The sum of primes from 1 to {m} is: {total}")
print(f"The number of primes from 1 to {m} is: {primeCount}")ss
