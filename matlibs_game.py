
print("Welcome to Mad Libs Game!")

name = input("Enter a name: ")
place = input("Enter a place: ")
adjective = input("Enter an adjective: ")
animal = input("Enter an animal: ")
food = input("Enter a food: ")
verb = input("Enter a verb: ")

story = f"""
One day, {name} went to {place}.
Suddenly, a {adjective} {animal} appeared!
{name} was surprised and started to {verb}.
After that, they enjoyed eating {food}.
It was the funniest day ever!
"""


print("\nYour Mad Libs Story:")
print(story)