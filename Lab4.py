# Program Name: Lab4.py (use the name the program is saved as)
# Course: IT1114/Section XXX
# Student Name: Luca Schiavone
# Assignment Number: Lab#4
# Due Date: 02/09/ 2025
# Purpose: What does the program do (in a few sentences)?
# List specific resources used to complete the assignment.

def roomCost(night , type):
    i = night * type
    print("Room cost:" ,float(i))
    return float(i)

def mealCost(brunch , dinner):
    a = brunch * 25
    b = dinner * 75
    c = (a + b) * .15
    print("meal cost:" , float((a+b+c)))
    return float(a+b+c)

def excursionCost(event1 , event2 , event3, event4, people):
    a = event1
    b = event2 * people
    c = event3 * people
    d = event4
    print("Excursion Cost: ", float(a+b+c+d))
    return float(a+b+c+d)

def totalCost(room , meal , excursion):
    total = room + meal + excursion
    print("Total cost:" , float(total))
    return float(total)

night = (float(input("Number of nights: ")))
people = float(input("Number of people: "))
print("Room type: ")
print("(1) - Two Queen Beds")
print("(2) - One King Bed")
print("(3) - Queen Suite")
print("(4) - King Suit")
type = float(input("Select type: "))
if type == 1:
    type = 375
if type == 2:
    type = 350
if type == 3:
    type = 525
if type == 4:
    type = 475
brunch = float(input("How many brunches: "))
dinner = float(input("How many dinners: "))
event1 = input("Picnic?: ")
event2 = input("Snorkeling?: ")
event3 = input("Guided Hike?: ")
event4 = input("Boat Dinner?: ")
if event1 == "y":
    event1 = 50
if event1 == "n":
    event1 = 0
if event2 == "y":
    event2 = 25
if event2 == "n":
    event2 = 0
if event3 == "y":
    event3 = 17
if event3 == "n":
    event3 = 0
if event4 == "y":
    event4 = 200
if event4 == "n":
    event4 = 0

totalCost(roomCost(night, type) ,mealCost(brunch, dinner), excursionCost(event1 , event2 , event3, event4, people))




