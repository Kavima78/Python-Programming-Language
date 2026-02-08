friends = ["kavi" ,  "imthi" , "aryaan" , "aaliya"]
print(friends)
print(friends[0]) #we can access individual value by using an index from 0
print(friends[2])
print(friends[3])
friends = ["kavi" ,  0 , False]#we can give numbers booleans also
print(friends)

friends = ["kavi" ,  "imthi" , "aryaan" , "aaliya"]
print(friends[-1]) #when we use - negative it starts indexing from back of the list
print(friends[-2])

print(friends[1:]) # this will grab the element at the index position 1 and the all other elements after that
print(friends[1:3]) # we can also specify a range # this will grab the element from 1 upto 3 but not including 3

#we can also modify elements in the list
friends = ["kavi" ,  "imthi" , "aryaan" , "aaliya"]
friends[0] = "bujji"
print(friends[0])