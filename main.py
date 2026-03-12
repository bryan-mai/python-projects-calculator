print('The first project - Calculator')
number_1 = input("Enter fist number: ")
number_2 = input("Enter second number: ")
method = input("Enter the method: ")
result = 0
if method == "+":
    result = int(number_1) + int(number_2)
elif method == "-":
    result = int(number_1) - int(number_2)
elif method == "*":
    result = int(number_1) * int(number_2)
elif method == "/":
    if int(number_2) != 0:
        result = int(number_1) / int(number_2)
    else:
        print("The divisor must be different from 0.")

print(f'The result is: {result}')