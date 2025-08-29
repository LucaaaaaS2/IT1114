def incometax(income):
    if income < 10000:
        tax = .023 * income
    if 10000 <= income <= 50000:
        tax = .045 * income
    if income > 50000:
        tax = .061 * income
    print(tax)
    return

def maritalstatus(status, incometax, length):
    if status == "y":
        incometax = incometax - (length * 1.62)
    print(float(incometax))
    return

total_income = float(input("What was your total income for this tax year?: "))
income_tax = incometax(total_income)
status = input("Are you married? [y/n]: ")
length = 0
if status == "y":
    length = float(input("How long have you been married?: "))
maritalstatus(status, income_tax, length)
elevation = int(input("Is the elevation of your home address below-1, at- 2, above- 3 sea level?[1/2/3]: "))
