print("import statement")
import math 
print("square of 25:",math.sqrt(25))
print("factorial:",math.factorial(5))

print("from import")
from math import sqrt,pow
print("square:",sqrt(36))
print("power:",pow(2,3))

print("import alias")
import math as m
print("square of 49:",m.sqrt(49))
print("pi value:",m.pi)

print("dir () function")
print("available functions and attributes from math module:")
print(dir(math))
