import random

list = ["rock", "paper", "scissor"]

while(True):
    stick = random.choice(list)

    print("Enter your choice rock/paper/scissor")
    user_input = input().lower()

    if(stick == "rock" and user_input == "scissor"):
        print("OMG outtt")

    elif stick == "paper" and user_input == "rock":
        print("OMG outtt")

    elif stick == "scissor" and user_input == "paper":
        print("OMG outtt")

    elif(user_input == "rock" and stick == "scissor"):
        print("congraluations won")
    
    elif user_input == "paper" and stick == "rock":
        print("congraluations won")
    
    elif user_input == "scissor" and stick == "paper":
        print("congraluations won")
    else:
        print("Computer chose:", stick)
        print("draw")