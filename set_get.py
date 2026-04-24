class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
        self.__gears = 3

    @property
    def gears(self):
        return f'Number of gears: {self.__gears}'

    @gears.setter
    def gears(self, newGears):
        if newGears > 0:
            self.__gears = newGears
        else:
            return 0


v1 = Vehicle("VW", "Beetle")
print(v1.gears())
v1.gears()