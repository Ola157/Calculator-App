# Calculator App

## Overview

This is a simple command-line calculator built with Python. It supports basic arithmetic operations—addition, subtraction, multiplication, and division. The program displays an ASCII art logo at launch and allows users to perform multiple calculations in sequence without restarting the program.

## Demo

![alt text](<calculatop app.gif>)

## How It Works

The calculator:

1. Prints an ASCII art logo on startup.
2. Prompts the user for the first number.
3. Displays available operations (`+`, `-`, `*`, `/`).
4. Asks for an operator and the next number.
5. Performs the calculation and shows the result.
6. Lets the user decide whether to continue calculating with the result or start a new calculation.

The loop continues until the user chooses to stop.

## How to Run

1. Make sure you have **Python 3.7+** installed.
2. Clone or download this project to your local machine.
3. Run the script in a terminal:

```bash
python calculator.py
```

4. Follow the on-screen prompts to perform calculations.

## Resources

* [ASCII Art Generator](https://ascii.co.uk/art) – for creating the calculator logo.

---

Would you like me to also add instructions for installing the `art` library via `pip install art`, since your code uses `from art import logo`?
