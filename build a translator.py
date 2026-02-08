'''
Translator program
iraffe language
vowels -> g example dog->dgg if it is a vowel we are gonna change or not
her that one piece of information is phrase
'''
#defining translate function and then how to convert english language into giraffe language

def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter in "AEIOUaeiou": # if letter.lower() in "aeiou":
            translation = translation+"g"
        else:
            translation = translation + letter
    return translation

print (translate(input("Enter a phrase:")))


#if we give capital A E I O U we should get upper case G

def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter.lower() in "aeiou":
            if letter.isupper():
                 translation = translation+"G"
            else:
                translation = translation+"g"
        else:
            translation = translation + letter
    return translation

print (translate(input("Enter a phrase:")))


