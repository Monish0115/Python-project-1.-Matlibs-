
low = 1
high = 100
attempts = 0

print("Think of a number between 1 and 100!")

while True:
    guess = (low + high) // 2
    attempts += 1

    print("Computer guesses:", guess)

    feedback = input("Is it (H)igher, (L)ower, or (C)orrect? ").lower()

    if feedback == "h":
        low = guess + 1

    elif feedback == "l":
        high = guess - 1

    elif feedback == "c":
        print("Computer guessed your number!")
        print("Attempts:", attempts)
        break

    else:
        print("Invalid input! Enter H, L, or C.")
