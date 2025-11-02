print("***** Welcome to Calculator *****")
print()

# Creating functions for each arithmetic calculations:-

def add(num1, num2):
    return num1 + num2 #for addition

def sub(num1, num2): # For subtraction 
    return num1 - num2

def mul(num1, num2): # for multiplication 
    return num1 * num2

def div(num1, num2): # for division
    if num2 == 0:
        return "Error!\nDivision by Zero is not possible."
    else:
        return num1 / num2

# Taking input from the user
while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except:
        print("Invalid Input!")
        break

    print()

    n = input('''Which arithmetic operation would you like to perform?\n1 for Addition\n2 for Subtraction\n3 for Multiplication\n4 for Division\n\nEnter choice here: ''')

    print()

    # Using if-elif-else statement to perform the chosen operation
    if n == '1':
        print(num1, "+", num2, "=", add(num1, num2))
    elif n == '2':
        print(num1, "-", num2, "=", sub(num1, num2))
    elif n == '3':
        print(num1, "x", num2, "=", mul(num1, num2))
    elif n == '4':
        print(num1, "÷", num2, "=", div(num1, num2))
    else:
        print("Invalid Input!")
    
    

