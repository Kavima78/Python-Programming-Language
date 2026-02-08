#using dictionaries in python
#dictionary is a special structure in python which allows us to store information  in key value pairs
# we can create a bunch of those key value pairs and then when we want to access a specific piece of information
# inside the dictionary we just refer to ie by its key .
#like a regular dictionary. a word have a definition associated to that word
#here the word would be the key and the value would be the actual definition
# this program allow us to convert a three-digit month name into the full month name
# key should be unique. Jan Feb. not jan jan.
monthConversions ={
    "0" : "January",
    "Feb" : "February",
    "Mar" : "March"
}


#one way print(monthConversions["Mar"])
#other way
print(monthConversions.get("0"))
#try this
print(monthConversions.get("Luv"))
print(monthConversions.get("Luv","Not a valid key"))

