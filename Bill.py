unit = int(input("Enter your unit: "))

bill = 0

if (unit >= 500):
    u1 = (unit - 500) * 15
    bill += u1

if (unit >= 250):
    u2 = (unit - 250) * 10
    bill += u2

if (unit >= 100):
    u3 = (unit - 100) * 5
    bill += u3

if (unit < 100 and unit > 0):
    u4 = unit * 2
    bill += u4

print(f"Your bill is: {bill} Rs")
