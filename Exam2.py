import math

def sphere(r1):
    return (4/3) * math.pi * r1**3 / 2

def cylinder(r,h):
    return math.pi * r**2 * h

def total(r1,r,h):
    sphere_vol = sphere(r1)
    cylinder_vol = cylinder(r,h)
    return sphere_vol + cylinder_vol

r1 = float(input("radius of sphere?:"))
r = float(input("radius of tower?:"))
h = float(input("height of tower?:"))

volume = total(r1,r,h)

print(f"total volume is {volume} cubic meters")
