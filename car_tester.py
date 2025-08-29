from module6 import Car

car1 = Car("2017","ford","focus")
car2 = Car("2001","honda","civic")

car1.set_milage_miles(35000)
car2.set_milage_kilo(50000)

print("car1:", car1.get_milage_miles())
print("car2:", car2.get_milage_kilo())

print("car1:", car1.get_milage_kilo())
print("car2:", car2.get_milage_miles())