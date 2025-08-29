# Program Name: Exam1.py (use the name the program is saved as)
# Course: IT1114
# Student Name: Luca Schiavone
# Assignment Number: Exam1.py
# Due Date: 02/16/ 2025
# Purpose: What does the program do (in a few sentences)?
# List specific resources used to complete the assignment.

income_tax = 0
room = 0
income = int(input("What was your total income for this tax year?: "))
if income < 10000:
    income_tax = .023 * income
if 10000 <= income <= 50000:
    income_tax = .045 * income
if income > 50000:
    income_tax = .061 * income
print(income_tax)
status = input("Are you married? [y/n]: ")
married_status = 0
if status == "y":
    married_status = int(input("How long have you been married?:"))
    income_tax = income_tax - (1.62 * married_status)
elevation = int(input("Is the elevation of your home address below-1, at- 2, above- 3 sea level?[1/2/3]: "))
tax = 0
if elevation == 1:
    income_tax = income_tax + 18.32
if elevation == 2:
    tax = income * .016
    income_tax = income_tax + tax
if elevation == 3:
    room = int(input("how many bedroom in house?: "))
    room = room * 5
    income_tax = income_tax + room
print(f"The total tax for {income} is: {income_tax}")
