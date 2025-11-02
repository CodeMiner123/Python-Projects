usr_inp = input("Enter your sentences: ")
usr_inp = usr_inp.strip()
usr_inp = usr_inp.lower()

alpha = {}


chars = "abcdefghijklmnopqrstuvwxyz"

for i in chars:
    if i in usr_inp:
        alpha[i] = usr_inp.count(i)
    # elif i not in usr_inp:
    #     alpha[i] = 0
    

for j in alpha:
    print(j,": " + str(alpha[j]))
     

