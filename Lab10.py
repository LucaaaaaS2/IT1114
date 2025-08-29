class Worker:
    def __init__(self):
        self.employee = None
        self.office = None
        self.name = ""
        self.birthdate = (None,None,None)
        self.totalhours = 0
        self.overtimehours = 0
        self.hourlypay = 0
        self.overtimepay = 0

    def get_employee_number(self):
        return self.employee
    def set_employee_number(self, x):
        if not isinstance(x,int):
            raise TypeError("emplotee number must be an integer")
        self.employee = x

    def get_office_number(self):
        return self.office
    def set_office_number(self, x):
        if not (100 <= x <= 500):
            raise ValueError("office number ,ust bne between 100 and 500")
        self.office = x


    def get_name(self):
        return self.name
    def set_name(self, x):
        if not x or x.strip() == "":
            raise ValueError("name cannot be empty.")
        for char in ['_', '.','-']:
            x = x.replace(char, '')
        self.name = x.strip()

    def get_birthdate(self):
        return self.birthdate
    def set_birthdate(self, m, d, y):
        if m != range(1,13):
            raise ValueError("month must be between 1 and 12.")
        elif d != range (1,32):
            raise ValueError("day must be between 1 and 31.")
        self.birthdate = (m,d,y)

    def get_hours_worked(self):
        return self.totalhours
    def add_hours(self ,x):
        if x < 0:
            raise ValueError("hours worked cannot be negative")
        if x > 9:
            self.totalhours += 9
            self.overtimehours += (x-9)
        else:
            self.totalhours += x

    def get_hours_overtime(self):
        return self.overtimehours

    def set_hourly_salary(self, x):
        if x < 0:
            raise ValueError("hourly salary cannot be negative.")
        self.hourlypay = x


    def set_overtime_salary(self, x):
        if x < 0:
            raise ValueError("overtime salary cannot be negative.")
        self.overtimepay = x


    def get_hourly_salary(self):
        return self.hourlypay

    def get_overtime_salary(self):
        return self.overtimepay

    def get_pay(self):
        return int((self.get_hours_worked() * self.hourlypay) + (self.overtimehours * self.overtimepay))
