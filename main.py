''' have a chatbot answer Write a function called repeat that takes a string and an integer and prints the string the given number of times.
def repeat(text, times):
    for i in range(times):
        print(text)
## without the for loop
def repeat(text, times):
    count = 0
    while count < times:
        print(text)
        count += 1
## have it create ad-lib songs
def verse(name, action, place):
    print(f"{name} is {action} in the {place}")
    print(f"{action.capitalize()} all day long")
    print()


def chorus(adlib, times):
    for i in range(times):
        print(adlib)
    print()


def adlib_song(name, action, place, adlib):
    verse(name, action, place)
    chorus(adlib, 3)
    verse(name, action, place)
    chorus(adlib, 2)
## asks what's wrong with print twice
def print_twice(string):
    print(cat)
    print(cat)
## You named the parameter string, But inside the function you’re trying to print cat, cat does not exist, so Python will throw a NameError
def print_twice(string):
    print(string)
    print(string)
'''
def print_right(text):
    length = len(text)
    space = 40 - length
    print(" " * space + text)
print_right("Monty")
print_right("Python's")
print_right("Flying Circus")

def triangle(string, height):
    for i in range(1, height + 1):
        print(string * i)
triangle('L', 5)

def rectangle(string, width, height):
    for i in range(height):
        print(string * width)
rectangle('H', 5, 4)

def bottle_verse(number):
    print(number, "bottles of beer on the wall")
    print(number, "bottles of beer")
    print("Take one down, pass it around")
    print(number - 1, "bottles of beer on the wall")
for i in range(99, 0, -1):
    bottle_verse(i)
    print()