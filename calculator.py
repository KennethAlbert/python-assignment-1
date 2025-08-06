def calculator():
   
    print("Welcome to the Basic Calculator! 🧮")

        
    num1 = float(input("Enter the first number: "))

    
    num2 = float(input("Enter the second number: "))

    # Get the operation from the user
    while True:
        operation = input("Enter the operation (+, -, *, /): ").strip()
        if operation in ['+', '-', '*', '/']:
            break # Exit loop if input is a valid operation
        else:
            print("Invalid operation. Please enter +, -, *, or /.")

    result = None # Initialize result variable

    # Perform the calculation based on the operation
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
        else:
            print("Error: Cannot divide by zero! 🚫")
            return 
    
    if result is not None:
        if result == int(result):
            result_display = int(result)
        else:
            result_display = result

        num1_display = int(num1) if num1 == int(num1) else num1
        num2_display = int(num2) if num2 == int(num2) else num2

        print(f"{num1_display} {operation} {num2_display} = {result_display}")

calculator()
