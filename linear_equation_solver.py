print("                Linear Equation Solver (2x2)                ")
print("------------------------------------------------------------")

a1 = float(input("\nEnter a1: "))
b1 = float(input("Enter b1: "))
c1 = float(input("Enter c1: "))

a2 = float(input("Enter a2: "))
b2 = float(input("Enter b2: "))
c2 = float(input("Enter c2: "))

det = a1*b2 - a2*b1

if det == 0:
    print("No unique solution exists (determinant = 0).")
else:
    x = (c1*b2 - b1*c2) / det
    y = (a1*c2 - c1*a2) / det
    print(f"Solution: x = {x}, y = {y}")
