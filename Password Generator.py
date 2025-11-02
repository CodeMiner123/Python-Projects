import random

usr_inp = int(input("Enter the length of the password: "))

chars = 'abcdefghijklmnoprstuvwxyz1234567890_-+=!@#$%^&*()'

for i in range(1, usr_inp+1):
    password = random.choice(chars)
    print(password, end='')
    
    

        