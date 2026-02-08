#creating a boolean variable to check man or not. her we are using two variables is_male ia_tall


is_male = True
if is_male:
    print("you are a male")



#or
is_male = True
is_tall = True
if is_male or is_tall:
    print("you are a male or tall or both")
else:
    print("you neither male nor tall")



is_male = False
is_tall = False
if is_male or is_tall:
    print("you are a male or tall or both")
else:
    print("you neither male nor tall")


#and
is_male = False
is_tall = False
if is_male and is_tall:
    print("you are a tall male")
else:
    print("you are either not male or not tall or both")




is_male = False
is_tall = False
if is_male and is_tall:
    print("you are a tall male")
elif is_male and not (is_tall):
    print("you are a short male ")
elif not(is_male) and is_tall:
    print("you are not a male but are tall")
else:
    print("you are not a male not tall")

# check with different true false condition