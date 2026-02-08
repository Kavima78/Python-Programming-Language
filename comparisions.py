#Another way to use if statements
#creat a python fun . this fun is going to give us the max num that we pass into it.
# this fun is going to take three parameters as inputs and it is going to print out the biggest num thst we give it

def max_num(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return  num2
    else:
        return num3

print(max_num(3,10,5))

#we can compare different data types(num, string, boolean)
#we can use other comparision operators >= <= ==