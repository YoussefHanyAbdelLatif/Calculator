while True:
    print("\n===== Calculator =====")

    num1 = float(input("Enter first number: "))
    operator = input("Choose operation (+, -, *, /): ")
    num2 = float(input("Enter second number: "))

    if operator == "+":
        result = num1 + num2

    elif operator == "-":
        result = num1 - num2

    elif operator == "*":
        result = num1 * num2

    elif operator == "/":
        if num2 == 0:
            print("Error! Cannot divide by zero.")
            continue
        result = num1 / num2

    else:
        print("Invalid operation.")
        continue

    print("Result =", result)

    choice = input("\nDo you want another calculation? (yes/no): ").lower()

    if choice == "no":
        print("Thanks for using my calculator!")
        break