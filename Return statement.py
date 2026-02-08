#2^3 cube
#here the parameter that we are going to  pass is num
#we can use any data type string boolean


def cube(num):
    return num*num*num

print(cube(3))
# try without return
#function can communicate back. we can get information back thats what the return keyword can allow us to do.
def cube(num):
    return num*num*num
    #print(code) this line will not work. because return means breaks out of the function.
result = cube(4)
print(result)

