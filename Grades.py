s = float(input("Enter your Science marks: "))
m = float(input("Enter your Maths marks: "))
e = float(input("Enter your English marks: "))
h = float(input("Enter your Hindi marks: "))
c = float(input("Enter your Computer marks: "))

total = s + m + e + h + c

percentage = (total/500)*100

if (percentage >= 90):
    print("Your Grade is A+")
elif (percentage >= 80):
    print("Your Grade is A")
elif (percentage >= 70):
    print("Your Grade is B+")
elif (percentage >= 60):
    print("Your Grade is B")
elif (percentage >= 50):
    print("Your Grade is C")
elif (percentage >= 40):
    print("Your Grade is D")
elif (percentage <= 30):
    print("You are Failed")