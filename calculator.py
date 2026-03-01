import math

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def sin(x):
    return math.sin(math.radians(x))

def cos(x):
    return math.cos(math.radians(x))

def tan(x):
    return math.tan(math.radians(x))

def print_menu():
    print("\nSelect operation:")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Sine (degrees)")
    print("6. Cosine (degrees)")
    print("7. Tangent (degrees)")
    print("8. Exit")

def main():
    while True:
        print_menu()
        choice = input("Enter choice(1/2/3/4/5/6/7/8): ")

        if choice == '8':
            print("Exiting calculator. Goodbye!")
            break

        if choice in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))
            except ValueError:
                print("Invalid input. Please enter numeric values.")
                continue

            if choice == '1':
                print(f"{num1} + {num2} = {add(num1, num2)}")
            elif choice == '2':
                print(f"{num1} - {num2} = {subtract(num1, num2)}")
            elif choice == '3':
                print(f"{num1} * {num2} = {multiply(num1, num2)}")
            elif choice == '4':
                print(f"{num1} / {num2} = {divide(num1, num2)}")

        elif choice in ('5', '6', '7'):
            try:
                angle = float(input("Enter angle in degrees: "))
            except ValueError:
                print("Invalid input. Please enter a numeric value.")
                continue

            if choice == '5':
                 print(f"sin({angle}) = {sin(angle)}")
            elif choice == '6':
                 print(f"cos({angle}) = {cos(angle)}")
            elif choice == '7':
                 print(f"tan({angle}) = {tan(angle)}")
        
        else:
            print("Invalid Input")

if __name__ == "__main__":
    main()
