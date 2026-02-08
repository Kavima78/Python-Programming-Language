#tuple is a type of data structure which basically means it's a container where we can store different values
#tuple has some key differences form list

#creating a tuple
#commomn example of tuple is coordinates (creating variable name called coordinates and set this equal to in open and close parentheses)

coordinates=(4,5)  #tuple is unique 3tuple is immutable means tuples can't be changed or modified.
#once we create a tuple we can change or modify any elements inside
print(coordinates[0])
print(coordinates[1])

#if we want to change one of th elements try this coordinates[1] =10 .this won't work coz this is immutable

#if we want to create a list we will use the square brackets instead of parentheses then we could assign diff values

#but we can create other coordinates

coordinates = [(4,5),(5,6),(6,7)]
print(coordinates)

