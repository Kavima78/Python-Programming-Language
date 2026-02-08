#in this program we are gonna specify a secret word. so we  will have  a word that inside of our program adn then the user
# can interact with the program and try to guess the secret word.
# first create a variable(secret_word) to store our secret word(giraffee)

secret_word = "giraffe"
guess = ""
while guess != secret_word:
    guess = input("Enter guess : ")
print (" you win !")
#above code will go on for a multiple times

#below code we are gonna set the limits
secret_word = "giraffe"
guess = ""
guess_count=0
guess_limit =3
out_of_guesses=False

while guess != secret_word and not(out_of_guesses):
    if guess_count < guess_limit:
        guess = input("Enter guess : ")
        guess_count = guess_count+1
    else:
        out_of_guesses = True
if out_of_guesses:
    print( "out of guess, you lose! ")
else:
    print (" you win !")


