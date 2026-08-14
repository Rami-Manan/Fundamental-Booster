🧑‍💻 Interactive Personal Data Collector

A beginner-friendly Python console project that collects basic personal information from a user, displays the entered values with their Python data types and memory addresses, and calculates an approximate year of birth from the user's age.

📌 Project Description

Interactive Personal Data Collector is a simple Python program designed to practice fundamental Python concepts through an interactive command-line interface.

The program asks the user for:

Name

Age

Height in meters

Favorite number

After collecting the information, it displays the stored values along with:

Their Python data types

Their object memory addresses using id()

It also uses Python's datetime module to estimate the user's year of birth based on the current year and entered age.

✨ Features

Interactive user input

String, integer, and floating-point data handling

Type inspection using type()

Object identity inspection using id()

Basic arithmetic operations

Current year retrieval with datetime

Clean console output

Beginner-friendly Python syntax

🛠️ Concepts Used

This project demonstrates several important Python fundamentals:

Concept

Usage

input()

Reads information from the user

int()

Converts age and favorite number to integers

float()

Converts height to a floating-point number

print()

Displays program output

f-strings

Formats output dynamically

type()

Shows the data type of a value

id()

Shows the identity/address-like identifier of an object

datetime

Gets the current year

Arithmetic

Estimates the birth year

Variables

Stores user-provided information

▶️ How to Run

1. Install Python

Make sure Python 3.x is installed on your computer.

Check the installation with:

python --version

2. Run the program

Save the code as:

Fundamental.py

Then run:

python Fundamental.py

💻 Example Interaction

Welcome to the Interactive Personal Data Collector!

Please enter your name: Light
Please enter your Age: 20
Please enter your Height in meters: 1.75
Please enter your favorite number: 7

Thank you! Here is the information we collected:

Name: Light, Type: <class 'str'>, Memory Address: ...
Age: 20, Type: <class 'int'>, Memory Address: ...
Height: 1.75 meters, Type: <class 'float'>, Memory Address: ...
Favorite Number: 7, Type: <class 'int'>, Memory Address: ...

Your birth year is approximately: 2006 (based on your age of 20)

Thank you for using the Personal Data Collector. Goodbye!

Note: The value returned by id() can differ every time the program runs and should not be treated as a permanent memory address.

📂 Project Structure

Interactive-Personal-Data-Collector/
│
├── Fundamental.py
└── README.md

🎯 Learning Objectives

By building this project, you practice:

Declaring and using variables

Taking user input

Type conversion

Working with Python's built-in functions

String formatting with f-strings

Importing and using modules

Performing simple calculations

Understanding object identity in Python

🚀 Possible Improvements

This project can be extended with:

Input validation for invalid age, height, and number values

Better error handling with try / except

More personal data fields

BMI calculation

Age calculation from date of birth

Saving collected data to a file

Menu-based interaction

Reusable functions instead of keeping everything in the global scope

📜 License

This project is intended for learning and educational purposes. You can modify and reuse the code for your own practice.
