import random
class account_holder:
    def __init__(self, name, email, age, account_no, cvv, money_deposited, money_withdrawed):
        self.name = name
        self.email = email
        self.age = age
        self.account_no = account_no
        self.cvv = cvv
        self.money_deposited = money_deposited
        self.money_withdrawed = money_withdrawed
    
    def deposit(self, money_for_d):
        self.current_balance += money_for_d
        person.money_deposited += money_for_d
        return self.current_balance
    def withdraw(self, money_for_w):
        if (money_for_w > self.current_balance):
            return f'''Insufficient balance!
        '''
        else:
            self.current_balance -= money_for_w
            person.money_withdrawed += money_for_w
            return self.current_balance
    
        
used_numbers = set()

def generate_cvv():
    return str(random.randint(100, 999))
        
def generate_account_number():
    while True:
        num = random.randint(100000000000, 999999999999)
        if num not in used_numbers:
            used_numbers.add(num)
            return num
        
person = account_holder()

person.name = input("Enter your name here: ")
person.age = int(input("Enter you age: "))
person.email = input("Enter your email: ")
print()
person.account_no = generate_account_number()
person.cvv = generate_cvv()

print(f"Your bank account no generated is: {person.account_no}")
print(f"Your cvv generated is: {person.cvv}")
print()

while f"{str}{int}@gmail.com" not in person.email:
    print("This is not a gmail account!")
    person.email = input("Enter your email: ")
    print()


acc_bal_inp = float(input(f'''Please Deposit some money in your account because your balance is: {round(person.current_balance, 2)}
Enter amount which you want to deposit: '''))
print()
person.money_deposited += person.deposit(round(acc_bal_inp, 2))

print(f"Your name is: {person.name}\nYour account balance is: Rs {round(person.current_balance, 2)}")
print()

while True:
    with_inp = input('''Would you like to withdraw or deposit some money (to/from) your bank account?
w for withdrawal
d for deposit
q for quit
Enter Your choice here: ''')
    print()
    
    if (with_inp == "q"):
        print("Thanks for making account and doing Transactions!")
        print()
        break  

    elif (with_inp == "w"):
            money_for_w = float(input("Enter money: "))
            print()
            if (money_for_w <= person.current_balance):
                print(f"Rs {round(money_for_w, 2)} has successfully withdrawn from your account!")
                print(f"Now your current balance is: Rs {round(person.withdraw(money_for_w), 2)}")
                print()
            else:
                print(person.withdraw(money_for_w))
    
    elif (with_inp == "d"):
            money_for_d = float(input("Enter money: "))
            print()
            print(f"Rs {round(money_for_d, 2)} has successfully deposited to your account!")
            print(f"Now your current balance is: Rs {round(person.deposit(money_for_d), 2)}")
            print()
            


    
    
