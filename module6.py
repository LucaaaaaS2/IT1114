class Car:
    def __init__(self, year , make , model):
        self.y = year
        self.ma = make
        self.mo = model
        self.color = -1
        self.milage = -1

    def get_milage_miles(self):
        return self.milage

    def set_milage_miles(self, miles):
        if miles >= 0:
            self.milage = miles
        else:
            return

    def get_milage_kilo(self):
        k = self.milage * 1.6
        return k

    def set_milage_kilo(self, k):
        m = k / 1.6
        self.milage = m


