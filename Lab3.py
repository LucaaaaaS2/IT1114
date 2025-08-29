 # Program Name: Lab3.py (use the name the program is saved as)
 # Course: IT1114L
 # Student Name: Luca Schiavone
 # Assignment Number: Lab3
 # Due Date: 02/02/ 2025
 # Purpose: What does the program do (in a few sentences)?
 # input sales person and sales for that individual 4 weeks add all sales for department
 # display total employees, sales manager earns 2% bonus and 5% bonus if department sales
 # exceed sales goal. TWO LOOPS REQUIRED
 # List Specific resources used to complete the assignment.
 # goggle to us {} to input data into line of code


sales_goal = float(input("Enter sales goal: "))
total_dept = 0
salespeople = 0
totalsales = 0
while sales_goal > 0:
    total_dept += 0
    salespeople += 1
    for week in range (1,5):
        weeksales = float(input(f"enter sales person {salespeople} sales for week {week}:" )) #help here because I was getting error with to many arguments
        totalsales += weeksales
    another = input("Is there another sales person?(y/n)")
    if another != "y":
        print(total_dept)
        break
print("number of employees: ", salespeople)
print("department sales goal: ", sales_goal)
print("total sales: ", totalsales)
mgrbonus = 0
if totalsales <= sales_goal:
    mgrbonus = totalsales * .02
else:
    mgrbonus = totalsales * .05
print("Mgr. bonus: ", mgrbonus)







