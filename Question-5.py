import math

class cse:
    def mech(self, r):
        area = math.pi * (r ** 2)
        print(f"Area of the circle with radius {r}: {area:.2f}")

radius = float(input("Enter the radius of the circle: "))
obj = cse()
obj.mech(radius)
