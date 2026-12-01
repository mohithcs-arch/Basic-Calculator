# Basic Calculator
# Performs addition, subtraction, multiplication, division and modulus.

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    return a / b

def modulus(a, b):
    if b == 0:
        return "Error: cannot divide by zero"
    return a % b

def main():
    print("=== Basic Calculator ===")
    operations = {"1": add, "2": subtract, "3": multiply, "4": divide, "5": modulus}
    while True:
        print("\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Modulus\n6. Exit")
        choice = input("Choose an option (1-6): ").strip()
        if choice == "6":
            print("Goodbye!")
            break
        if choice not in operations:
            print("Invalid choice, try again.")
            continue
        try:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
        except ValueError:
            print("Please enter valid numbers.")
            continue
        print("Result:", operations[choice](a, b))

if __name__ == "__main__":
    main()
