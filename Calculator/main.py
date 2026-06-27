while True:
    a_input = input("Enter the first number (or q to quit): ")
    if a_input.lower() == "q":
        print("Goodbye!")
        break

    try:
        a = int(a_input)  # use a_input, don't ask again
        b = int(input("Enter the second number: "))

        print("What kind of operation do you want to perform.\nPress + for addition\nPress - for subtraction\nPress * for multiplication\nPress / for division")

        o = input("Enter Operation: ")
        match o:
            case "+":
                print(f"The result is {a + b}")
            case "-":
                print(f"The result is {a - b}")
            case "*":
                print(f"The result is {a * b}")
            case "/":
                print(f"The result is {a / b}")
            case _:
                print("Invalid operation. Try again.")

    except Exception:
        print("Enter a valid number.")