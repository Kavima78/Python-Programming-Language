#using functions with lists in python  is the most important structure where we can store our important information
#A list basically allows you to take a bunch of different values and organize them and store them inside
# own little list structure
lucky_numbers = [4,5,6,710,12,1,3,8,9]
friends=["kavi", "imthi", "Aryaan", "Aaliya"]
print (friends)

#extend fun allow you to take  a list and append another list onto the end of it
friends.extend(lucky_numbers)
print (friends)
friends.append("jim")#allow to append an item end of the list
print (friends)
friends.insert(1,"kevin")#not en but at particular index position#this will happen with the two parameters index position and the element
print (friends)
friends.remove("jim")#remove particular element
print (friends)
friends.clear()#to remove all the element
print(friends)
friends=["kavi", "imthi", "Aryaan", "Aaliya"]
friends.pop()#this will pop the last element from the list removed the last element
print(friends)
friends=["kavi", "imthi", "Aryaan", "Aaliya"]
print(friends.index("kavi"))
friends=["kavi", "kavi","kavi","imthi", "Aryaan", "Aaliya"]
print(friends.count("kavi"))
friends=["kavi", "imthi", "Aryaan", "Aaliya"]
friends.sort()#this will give the ascending order.alphabetical order
print(friends)
lucky_numbers.sort()
print(lucky_numbers)
lucky_numbers.reverse()
print(lucky_numbers)
lucky_numbers = [4,5,6,710,12,1,3,8,9]
lucky_numbers.reverse()
print(lucky_numbers)



friends2=friends.copy()
print(friends2)




