#Basic arithmetic operations +-*/

#num1 = input("Enter the first num: ")
# we can give like the above.but whatever the user enters we are going to convert into numbers so
# because generally in python whatever the user enters it will be converted into String so
# how can we immediately convert it into num
num1 = float(input("Enter the first number: "))
op = input("Enter the operator: ")
num2 = float(input("Enter the second number: "))

if op == "+" :
    print(num1 +num2)
elif op == "-" :
    print(num1 -num2)
elif op == "*":
    print(num1 *num2)
elif op == "/":
    print(num1 /num2)
else :
    print ("Invalid operator")


