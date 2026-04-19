# Martin Jeffrey
# 04/19/2026
# A calculator that performs basic arithmetic


def calculator():
    print("Welcome to the 1-100 Adder/Subtracter")
    
    while True:
        try:
            # 1. Ask for input
            print("\nEnter two numbers between 1 and 100.")
            num1 = float(input("First number: "))
            num2 = float(input("Second number: "))

            # 2. Validate range
            if not (1 <= num1 <= 100 and 1 <= num2 <= 100):
                print("Error: Please enter numbers only between 1 and 100.")
                continue

            # 3. Ask for operation
            operation = input("Choose operation (+ or -): ")

            # 4. Perform calculation
            if operation == '+':
                result = num1 + num2
                print(f"Result: {num1} + {num2} = {result}")
            elif operation == '-':
                result = num1 - num2
                print(f"Result: {num1} - {num2} = {result}")
            else:
                print("Invalid operator. Please use + or -.")
                continue
                
            # 5. Exit option
            cont = input("Do another? (y/n): ")
            if cont.lower() != 'y':
                break
                
        except ValueError:
            print("Invalid input: Please enter numeric values.")

if __name__ == "__main__":
    calculator()
