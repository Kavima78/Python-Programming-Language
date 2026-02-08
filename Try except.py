#catching errors in python. basically protects our prgram
# you cant divide a num by 0 this will throw some error
try:
    value= 10/0
    num = int(input("Enter a num:"))
    print(num)
except:
    print("Invalid input")

# in the above code two errors are happening .
# so we are gonna add two different except blocks to catch two different errors
try:
    value= 10/0
    num = int(input("Enter a num:"))
    print(num)
except ZeroDivisionError:
    print("Divided by zero")
except ValueError:
    print("Invalid input")



#to check the other scenario
try:
    #value= 10/0
    num = int(input("Enter a num:"))
    print(num)
except ZeroDivisionError:
    print("Divided by zero")
except ValueError:
    print("Invalid input")
#so depending on what breaks or what happens( we can specify and do different things)

try:
    value= 10/0
    num = int(input("Enter a num:"))
    print(num)
except ZeroDivisionError as err:    #we can store this error as a variable
    print(err) #this will print the error thst we got specifically
except ValueError:
    print("Invalid input")

