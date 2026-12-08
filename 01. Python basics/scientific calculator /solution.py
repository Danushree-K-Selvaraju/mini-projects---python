# Advanced scientific calculator

import math 

# To store history - create an empty list and put everything into it
History = []

print("=====================================================")
print("              SCIENTIFIC CALCULATOR ")
print("=====================================================")

while True:
    # ASKING THE USER WHAT MODE THEY WANT TO USE
    print("\n======== MAIN MENU ========")
    print("1. Basic Arithmetic")
    print("2. Advanced Mathematics")
    print("3. Percentage Calculator")
    print("4. View Calculation History")
    print("5. Clear History")
    print("6. Exit")

    mode = input("Enter the mode you want to use : ") # the user puts 1, 2, 3, 4, 5 or 6

    # Basic arithmetic operations:
    if mode == "1":

        #OPERATIONS 
        print("\nSelect an operation")
        print("1. Addition (+) : ")
        print("2. Subtraction (-) : ")
        print("3. Multiplication (*) : ")
        print("4. Division (/) : ")
        print("5. Modulus ")
        print("6. Floor Division")

        operation = input("Enter the operation : ")
        
        
        try:
            a = float(input("Enter First number : "))
            b = float(input("Enter the second number : "))
            if operation == "1":
                result = a + b
                symbol = "+"
            
            elif operation == "2":
                result = a - b
                symbol = "-"

            elif operation == "3":
                result = a*b
                symbol = "*"

            elif operation == "4":
                if b == 0:
                    print("Error : Division by zero! ")
                    continue
                result = a/b
                symbol == "/" 

            elif operation == "5":
                if b == 0:
                    print("Error : Division by zero! ")
                    continue
                result = a % b
                symbol = "%"

            elif operation == "6":
                if b == 0:
                    print("Error : Division by zero! ")
                    continue
                result = a // b
                symbol = "//"

            else:
                print("Invalid operation!")
                continue

            print("Result : ", result)

            # putting it into history list to save it
            History.append(f"{a} {symbol} {b} = {result} ")

        except ValueError:
            print("Invalid input! Enter numeric values.")


         # ADVANCED MATHEMATICS
    elif mode == "2":

        print("\n--- ADVANCED MATHEMATICS ---")
        print("1. Power")
        print("2. Square Root")
        print("3. Cube Root")
        print("4. Absolute Value")
        print("5. Factorial")

        operation = input("Select operation: ")

        try:
            a = float(input("Enter a number: "))

            if operation == "1":
                b = float(input("Enter exponent: "))
                result = a ** b
                expression = f"{a} ** {b}"

            elif operation == "2":
                if a < 0:
                    print("Error: Negative square root!")
                    continue
                result = math.sqrt(a)
                expression = f"sqrt({a})"

            elif operation == "3":
                result = math.copysign(abs(a) ** (1 / 3), a)
                expression = f"cuberoot({a})"

            elif operation == "4":
                result = abs(a)
                expression = f"abs({a})"

            elif operation == "5":
                if a < 0 or not a.is_integer():
                    print("Factorial requires a non-negative integer!")
                    continue
                result = math.factorial(int(a))
                expression = f"{int(a)}!"

            else:
                print("Invalid operation!")
                continue

            print("Result:", result)
            History.append(f"{expression} = {result}")

        except ValueError:
            print("Invalid input!")

        except OverflowError:
            print("Error: Result is too large!")

    # PERCENTAGE CALCULATOR
    elif mode == "3":

        print("\n--- PERCENTAGE CALCULATOR ---")
        print("1. Percentage of a number")
        print("2. Percentage increase")
        print("3. Percentage decrease")

        operation = input("Select operation: ")

        try:
            if operation == "1":
                number = float(input("Enter number: "))
                percentage = float(input("Enter percentage: "))

                result = (number * percentage) / 100
                expression = f"{percentage}% of {number}"

            elif operation == "2":
                original = float(input("Enter original value: "))
                new = float(input("Enter new value: "))

                if original == 0:
                    print("Error: Original value cannot be zero!")
                    continue

                result = ((new - original) / abs(original)) * 100
                expression = f"Percentage change from {original} to {new}"

            elif operation == "3":
                original = float(input("Enter original value: "))
                new = float(input("Enter decreased value: "))

                if original == 0:
                    print("Error: Original value cannot be zero!")
                    continue

                result = ((original - new) / abs(original)) * 100
                expression = f"Percentage decrease from {original} to {new}"

            else:
                print("Invalid operation!")
                continue

            print("Result:", result, "%")
            History.append(f"{expression} = {result}%")

        except ValueError:
            print("Invalid input!")

    # VIEW HISTORY
    elif mode == "4":

        print("\n--- CALCULATION HISTORY ---")

        if len(History) == 0:
            print("No calculations performed yet.")

        else:
            for item in History:
                print(item)

    # CLEAR HISTORY
    elif mode == "5":

        History.clear()
        print("Calculation history cleared!")

    # EXIT
    elif mode == "6":

        print("\nThank you for using Scientific Calculator!")
        print("Goodbye!")
        break

    else:
        print("Invalid choice! Please select between 1 and 6.")
