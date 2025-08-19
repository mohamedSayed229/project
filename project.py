
use = True

while use:

    num1 = float(input("pls enter first num : "))
    num2 = float(input("pls enter second num : "))
    operator = str(input("pls enter operator(+, -, *, /) : "))

    if operator == "+":
        print(num1 + num2)
    elif operator == "-":
        print(num1 - num2)
    elif operator == "*":
        print(num1 * num2)
    elif operator == "/" and num2 != 0:
        print(num1 / num2)
    else :
        print("error, pls enter correct info")
pass
    