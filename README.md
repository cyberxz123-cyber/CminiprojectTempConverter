# Temperature Converter (Celsius - Fahrenheit) using Conditional Statements

Mini project for **26GE005 Problem Solving Using C** (Module 1).

## Description

A menu-driven console program that converts temperatures between Celsius and
Fahrenheit. It uses `if-else` statements to check the input and describe the
weather, a `switch` for the menu, and shows type conversion between `int` and
`float`.

Features:

1. Celsius to Fahrenheit (with a weather description)
2. Fahrenheit to Celsius (with a weather description)
3. Celsius to Fahrenheit conversion table (start, end, step)
4. Celsius to Fahrenheit rounded to a whole number (explicit cast)
5. Exit

Temperatures below absolute zero are rejected, and typing text instead of a
number stops the program with an error message.

## Concepts used

- Conditional statements: `if`, `else if`, `else`, `switch`
- Type conversion: implicit (`9.0 / 5.0`) and explicit casting `(int)`
- Loops: `do-while` menu loop, `for` loop for the table
- Functions with parameters and return values

## How to compile and run

```
gcc -Wall -Wextra -o temperature_converter temperature_converter.c
./temperature_converter
```

## Formulas

- F = C x 9/5 + 32
- C = (F - 32) x 5/9

## Screenshots

| Celsius to Fahrenheit | Fahrenheit to Celsius |
|---|---|
| ![c2f](screenshots/1_celsius_to_fahrenheit.png) | ![f2c](screenshots/2_fahrenheit_to_celsius.png) |

| Conversion table | Below absolute zero and wrong choice |
|---|---|
| ![table](screenshots/3_conversion_table.png) | ![invalid](screenshots/4_invalid_input.png) |

## Team members

| Name | Roll No. |
|---|---|
| Prabhav Nandhan S | 7376261CS317 |
| Nagul Pranav S | 7376261CS297 |
| Nagul Prabhukumar | 7376261CS296 |
