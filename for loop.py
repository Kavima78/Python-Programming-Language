#for letter in "Giraffe Acandemy":
    #print(letter)

friends = ["ji", "jo", "ka"]
for name in friends:
    print(name)

for index in range(10): #0 to 9 not 10
    print(index)

for index in range(3,10): #3to 9 not 10 (second one not included in the range
    print(index)

#friends = ["ji", "jo", "ka"]
#len(friends)

friends = ["ji", "jo", "ka"]
for index in range(len(friends)):
    print(friends[index])

friends = ["ji", "jo", "ka"]
for index in range(5):
    if index == 0:
        print("First iteration")
    else:
        print("Not first")