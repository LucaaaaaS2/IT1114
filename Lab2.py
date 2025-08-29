 # Program Name: Lab2.py (use the name the program is saved as)
 # Course: IT1114L
 # Student Name: Luca Schiavone
 # Assignment Number: Lab2
 # Due Date: 01/26/ 2025
 # Purpose: What does the program do (in a few sentences)?
 # program asks who wants pizza or salad? 1 pizza feeds 4 people. pizza cost = 15.99 salad cost = 7.99 pizza > 10 == 15 % discount. salad > 10 == 15% discount
 # 7% delivery charge prior to discount or min 20 fee. Display the number meals ordered Determine and display the number of pizzas needed. Display the cost of the pizza
 # and display the cost of salads (before any discounts). Display the discount amount and
 # delivery charge. Finally display the total amount due.
 # List Specific resources used to complete the assignment.

peoplepizza = int(input(" How many people want pizza? "))
salad = int(input(" How many poeple want salad? "))
pizza = peoplepizza / 4
if (peoplepizza % 4) != 0 :
   pizza = pizza + 1
pizza = int(pizza)
print("pizzas ordered",pizza)
costpizza = float(pizza * 15.99)
if pizza >= 10:
   discountpizza = float(costpizza * .15)
   discount1 = costpizza - discountpizza
print("pizza cost" , costpizza)
costsalad = float(salad * 7.99)
if salad >= 10:
   discountsalad = float(costsalad * .15)
   discount2 = costsalad - discountsalad
print("salad cost" , costsalad)
ordered = float(costpizza + costsalad)
delivery = float(ordered * .07)
if delivery < 20 :
   delivery = 20
if pizza >= 10 and salad >= 10:
   totaldiscount = discountsalad + discountpizza
elif pizza >= 10 and salad < 10:
   totaldiscount = discountpizza
elif pizza < 10 and salad >= 10:
   totaldiscount = discountsalad
totalamount = ordered + delivery - totaldiscount
print("total", ordered)
print("discount total ", totaldiscount)
print("delivery fee", delivery)
print("Total amount ", totalamount)

