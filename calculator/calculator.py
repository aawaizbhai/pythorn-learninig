#python calculator

operator = input("Enter you operator (+ - * /):")
num1 = float(input("Enter you first number: "))
num2 = float(input("Enter you second number: "))

if operator == "+":
    result = num1 + num2
    print(round(result, 2))
elif operator == "-":
    result = num1 - num2
    print(round(result, 2))
elif operator == "*":
    result = num1 * num2
    print(round(result, 2))
elif operator == "/":
    if num2 == 0:
        print("cannot divide by zero")
    else:
        result = num1 / num2
        print(round(result, 2))  
else:
    print("INVALID OPERATOR")