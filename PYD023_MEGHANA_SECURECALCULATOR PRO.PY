"""
=========================================================
            SECURE CALCULATOR PRO
=========================================================
Concepts Used:
✔ Exception Handling (try, except, else, finally)
✔ Custom Exceptions
✔ File Handling
✔ Logging
✔ Input Validation
✔ OOP Basics
✔ Menu Driven Programming
=========================================================
"""

import logging
from collections import Counter

# -------------------- Logging Configuration --------------------

logging.basicConfig(
    filename="calculator_errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

HISTORY_FILE = "history.txt"

total_calculations = 0
error_list = []


# -------------------- Custom Exceptions --------------------

class InvalidNumberError(Exception):
    pass


class DivisionByZeroError(Exception):
    pass


# -------------------- Calculator Class --------------------

class SecureCalculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise DivisionByZeroError("Division by Zero")
        return a / b


# -------------------- Input Validation --------------------

def get_number(message):

    value = input(message)

    try:
        return float(value)

    except ValueError:
        raise InvalidNumberError("Invalid Number Entered")


# -------------------- Save History --------------------

def save_history(text):

    with open(HISTORY_FILE, "a") as file:
        file.write(text + "\n")


# -------------------- View History --------------------

def view_history():

    try:

        with open(HISTORY_FILE, "r") as file:

            data = file.read()

            if data.strip() == "":
                print("\nNo Calculation History Available.\n")
            else:
                print("\n========== Calculation History ==========\n")
                print(data)

    except FileNotFoundError:

        print("\nHistory File Not Found.\n")


# -------------------- View Error Report --------------------

def view_error_report():

    try:

        with open("calculator_errors.log", "r") as file:

            data = file.read()

            if data.strip() == "":
                print("\nNo Errors Recorded.\n")
            else:
                print("\n========== Error Report ==========\n")
                print(data)

    except FileNotFoundError:

        print("\nError Log File Not Found.\n")


# -------------------- Summary Report --------------------

def summary_report():

    print("\n========== SUMMARY REPORT ==========")

    print("Total Calculations :", total_calculations)

    print("Total Errors       :", len(error_list))

    if len(error_list) > 0:

        count = Counter(error_list)

        print("Most Common Error  :", count.most_common(1)[0][0])

    else:

        print("Most Common Error  : No Errors")

    print("====================================\n")


# -------------------- Main Program --------------------

calculator = SecureCalculator()

while True:

    print("\n===================================")
    print("      SECURE CALCULATOR PRO")
    print("===================================")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. View Calculation History")
    print("6. View Error Report")
    print("7. Exit")
    print("===================================")

    choice = input("Enter your choice : ")

    if choice == "5":
        view_history()
        continue

    elif choice == "6":
        view_error_report()
        continue

    elif choice == "7":
        summary_report()
        print("Thank You!")
        break

    elif choice not in ["1", "2", "3", "4"]:
        print("Invalid Menu Choice")
        logging.error("Invalid Menu Choice")
        error_list.append("Invalid Menu Choice")
        continue

    try:

        num1 = get_number("Enter First Number  : ")
        num2 = get_number("Enter Second Number : ")

        if choice == "1":

            result = calculator.add(num1, num2)
            operation = "+"

        elif choice == "2":

            result = calculator.subtract(num1, num2)
            operation = "-"

        elif choice == "3":

            result = calculator.multiply(num1, num2)
            operation = "*"

        elif choice == "4":

            result = calculator.divide(num1, num2)
            operation = "/"

    except InvalidNumberError as e:

        print("\nError :", e)

        logging.error(str(e))

        error_list.append("Invalid Number")

    except DivisionByZeroError as e:

        print("\nError :", e)

        logging.error(str(e))

        error_list.append("Division By Zero")

    except Exception as e:

        print("\nUnexpected Error :", e)

        logging.error(str(e))

        error_list.append("Unexpected Error")

    else:

        total_calculations += 1

        expression = f"{num1} {operation} {num2} = {result}"

        print("\nResult :", result)

        save_history(expression)

    finally:

        print("Operation Completed.")