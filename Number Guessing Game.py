import random

computer = random.randint(1, 10)

attempts = 5
attempts_taken = 0

n = int(input(f'''Computer: I've generated a number between 1 to 10
              
You've {attempts} attempts to guess
Enter your guess here: '''))

if n == computer:
    print("Your guessed right!")
    print()

else:
    while n != computer:
        attempts_taken += 1
        attempts -= 1
        
        if n < computer:
            print("Higher number please!")
            print()
        elif n > computer:
            print("Lower number please!")
            print()
        n = int(input(f'''Computer: You've {attempts} attempts left\nGuess again: '''))
        if n == computer:
            print("You've guessed right!")
            print()
            break
        
        elif attempts == 0:
            print(f"You've run out of attempts!\nThe number was: {computer}")
        

        
    
        
    
