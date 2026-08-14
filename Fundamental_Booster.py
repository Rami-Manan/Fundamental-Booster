print("Welcome to the  Interactive Personal Data Collector! ")

print("\n")

N = input("Please enter your name:")
A = int(input("Please enter your Age: "))
H = float(input("Please enter your Height in meters: "))
F = int(input("Please enter your favorite number: "))

print("\n")

print("Thank you! Here is the information we collected:")

print("\n")

print(f"Name: {N},(Type: {type(N)},Memory Address: {id(N)})")
print(f"Age: {A},(Type: {type(A)},Memory Address: {id(A)})")
print(f"Height: {H} meters,(Type: {type(H)},Memory Address: {id(H)})")
print(f"Favorite Number: {F},(Type: {type(F)},Memory Address: {id(F)})")

print("\n")

import datetime
year = datetime.datetime.now().year
print("Your birth year is approximately:", year - A,"(based on your age of ", A,")")

print("\n")

print("Thank you for using the Personal Data Collector. Goodbye!")
