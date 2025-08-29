D1 = 0
D2 = 0
D3 = 0
D4 = 0
D1 = input("Enter Department 1 total: ")
D2 = input("Enter Department 2 total: ")
D3 = input("Enter Department 3 total: ")
D4 = input("Enter Department 4 total: ")
D1 = float(D1)
D2 = float(D2)
D3 = float(D3)
D4 = float(D4)
Department_total = (D1 + D2 + D3 + D4)
print("Department total: ", Department_total)
D1_percent = D1 / Department_total * 100
D2_percent = D2 / Department_total * 100
D3_percent = D3 / Department_total * 100
D4_percent = D4 / Department_total * 100
print("Department 1 percentage: ", D1_percent)
print("Department 2 percentage: ", D2_percent)
print("Department 3 percentage: ", D3_percent)
print("Department 4 percentage: ", D4_percent)
