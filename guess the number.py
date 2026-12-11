import random

print("Welcome to Guess the Number!")


print("Enter difficulty number level")
print("1. easy, 2. medium, 3.hard")

diff = int(input("Enter the difficulty number: "))
if(diff==1):
    secret_num = random.randint(1, 50)
    print("I have selected a number between 1 and 50.")
elif(diff==2):
    secret_num = random.randint(1, 100)
    print("I have selected a number between 1 and 100.")
else:
    secret_num = random.randint(1, 500)
    print("I have selected a number between 1 and 500.")


guess = 0
attempts = 0 

while guess != secret_num:
    guess = int(input("Enter the guess number : "))

    attempts +=1
    if(guess < secret_num) :
        print("Higher")
    elif guess>secret_num :
        print("Lower")
    else:
        print("Congratulations!!!, You find the number")
        print("Total attempts", attempts)


    if attempts == 7:
        print("Sorry, attempts over the number is", secret_num)
    else:
        print("Remaining attempts", 7-attempts)

    play_again = input("Do you want to play again? (yes/no): ").lower()

    if play_again != "yes":
        print("Thanks for playing! Goodbye!")
        break