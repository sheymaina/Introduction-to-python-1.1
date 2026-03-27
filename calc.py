# prompt for second number
var_first = float(input("enter a number: "))

# prompt for second number
var_second = float(input("enter the second number: "))
operator = input("enter +, *, -, /: ")
# conditional statements for operators
if operator == "+":
    sum = var_first + var_second
    print(f"The sum of the two numbers is: {sum}")
elif operator == "*":
    product = var_first * var_second
    print(product)
elif operator == "-":
    subtraction = var_first - var_second
    print(subtraction)
else:
    division = var_first / var_second
    print(division)




    




