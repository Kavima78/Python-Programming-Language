#function is basically a collection of code which performs a specific tasks
#this will help organize the codes

#function keyword in python is def then we have to give a name. here, it is say_hi or sayhi both are same then ()
#colon# this def sayhi(): is saying to python, like ,all the code comes after this line is going to be inside our function
#and inorder to write code that's going to end up being inside the function,we actually have to intend it.
#the code that goes inside of this function needs to  be intended

def sayhi():
    print("Hello user")

#nothing will happen if we execute this code
#we have to call the function

sayhi() #this is so important

#when we write a function we are going to have additional information that gets passed in .
#these are called parameters. so a parameter is a piece of information  that we give to the function.



def say_hi(name):
    print("Hello " + name)
say_hi("Mike")
#we are allowing the code calling this function to tell it what name to say hi to up here, we can just say name in def say_hi(name) first
#This means whenever we call this say_hi function , we have to give it a name.
#if we have to call say_hi (), we have to include a name I here like say_hi("MIke")
#we can actually access this parameter or this variable inside our function  so chane the code from print ("Hello user") to print("hello"+name)

say_hi("John")

#we cna also add more parameters like name and age# passing two information
def say_hi(name,age):
    print("Hello " + name+ ",you are: " +age)
say_hi("Mike", "35")
say_hi("jo", "30")

#here we are allowing the function to receive two parameters
#we could pass in an integer instead of the age. but we have to convert this into str. but it's going to work the same.
#we could pass any type of data like strings, numbers, boolean, arrays into a function

def say_hi(name,age):
    print("Hello " + name+ ",you are: " +str(age))
say_hi("Mike", 35)
say_hi("jo", 18)






