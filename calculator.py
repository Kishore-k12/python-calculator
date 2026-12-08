
class Calculator:

    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def sub(a, b):
        return a - b

    @staticmethod
    def mul(a, b):
        return a * b

    @staticmethod
    def div(a, b):
        return a / b


def display_menu():
    print("\n========== PYTHON CALCULATOR ==========")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. View Calculation History")
    print("6. Exit")
    print("=======================================")


def main():

    history = []

    while True:

        display_menu()

        try:
            choice = int(input("Choose an operation: "))

        except ValueError:
            print("\nInvalid input! Enter a number.")
            continue

        if choice == 6:
            print("\nCalculator closed. Thank you!")
            break

        elif choice == 5:
            if not history:
                print("\nNo calculation history available.")
            else:
                print("\n===== CALCULATION HISTORY =====")
                for item in history:
                    print(item)

        elif choice in (1, 2, 3, 4):

            try:
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))

                if choice == 1:
                    result = Calculator.add(a, b)
                    operation = "+"

                elif choice == 2:
                    result = Calculator.sub(a, b)
                    operation = "-"

                elif choice == 3:
                    result = Calculator.mul(a, b)
                    operation = "*"

                elif choice == 4:
                    operation = "/"
                    result = Calculator.div(a, b)

                calculation = f"{a} {operation} {b} = {result}"

                print("\n========== RESULT ==========")
                print(calculation)
                print("============================")

                history.append(calculation)

            except ValueError:
                print("\nInvalid number! Please enter numeric values.")

            except ZeroDivisionError:
                print("\nError! Cannot divide by zero.")

        else:
            print("\nInvalid choice! Select between 1 and 6.")

        # Ask whether the user wants to continue
        continue_choice = input(
            "\nDo you want to continue? (yes/no): "
        ).strip().lower()

        if continue_choice == "no":
            print("\nCalculator closed. Thank you!")
            break

        elif continue_choice == "yes":
            print("\nStarting another calculation...")

        else:
            print("\nInvalid response. Returning to the menu.")


if __name__ == "__main__":
    main()
