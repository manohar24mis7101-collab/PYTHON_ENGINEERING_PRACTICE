def cli_calculator(a, b):
    addition = a + b
    subtraction = a - b
    multiplication = a * b

    if b != 0:
        division = a / b
    else:
        division = "Cannot divide by zero"
    return addition, subtraction, multiplication, division
again = True
while again:
    num = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = cli_calculator(num, num2)
  
    print("CLI CALCULATOR")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Addition:", result[0])
    elif choice == 2:
        print("Subtraction:", result[1])
    elif choice == 3:
        print("Multiplication:", result[2])
    elif choice == 4:
        print("Division:", result[3])
    else:
        print("Invalid choice")
    again = input("Do you want to continue? (yes/no): ")
    if again.lower() == "no":
        print("Calculator closed!")
        break
