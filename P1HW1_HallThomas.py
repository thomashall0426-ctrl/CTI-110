# Thomas Hall
# 10/30/2026
# P1HW1(CTI-110-2901)
# This program calculates an exponent and then adds and subtracts three integers.

print()
print("-----Calculating Exponents----")
print()
print()

base = int(input("Enter an integer as the base value: "))
exponent = int(input("Enter an integer as the exponent: "))

print()
print()
print(base, "raised to the power of", exponent, "is", base ** exponent, "!!")

print()
print()
print("-----Addition and Subtraction----")
print()
print()

first = int(input("Enter a starting integer: "))
second = int(input("Enter an integer to add: "))
third = int(input("Enter an integer to subtract: "))

result = first + second - third

print()
print()
print(first, "+", second, "-", third, "is equal to", result)
