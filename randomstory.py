
import random

print("================================")
print("       WELCOME TO MAD LIBS")
print("================================")

# Collect user inputs
name = input("Enter a name: ")
place = input("Enter a place: ")
adjective = input("Enter an adjective: ")
animal = input("Enter an animal: ")
food = input("Enter a food: ")
verb = input("Enter a verb: ")

# Multiple story templates
stories = [
    """
One day, {name} went to {place}.
Suddenly, a {adjective} {animal} appeared!
{name} started to {verb}.
After that, they enjoyed eating {food}.
It was the funniest day ever!
""",

    """
One morning, {name} visited {place}.
There, a {adjective} {animal} was eating {food}.
{name} decided to {verb} with the animal.
Everyone was surprised by this amazing adventure!
""",

    """
Breaking News!
{name} became famous in {place}.
A {adjective} {animal} was spotted eating {food}.
{name} decided to {verb} to save the day.
It became the biggest news of the year!
""",

    """
Once upon a time, {name} discovered a secret in {place}.
Inside was a {adjective} {animal}.
It offered {food} and asked {name} to {verb}.
And so, a magical adventure began!
"""
]

# Randomly select a story
selected_story = random.choice(stories)

# Insert user inputs into the selected story
final_story = selected_story.format(
    name=name,
    place=place,
    adjective=adjective,
    animal=animal,
    food=food,
    verb=verb
)

# Display final story
print("\n================================")
print("        YOUR RANDOM STORY")
print("================================")
print(final_story)
print("================================")
