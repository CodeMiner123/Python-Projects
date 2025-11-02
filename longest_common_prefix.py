strs1 = input("Enter first: ")
strs2 = input("Enter second: ")
strs3 = input("Enter third: ")
 

prefix = ""



continuing = ""
for i in strs1:
    continuing += i
    if strs2.startswith(continuing) == True and strs3.startswith(continuing) == True:
        prefix += i

    elif strs2.startswith(continuing) == False and strs3.startswith(continuing) == False:
        break



print(prefix)
