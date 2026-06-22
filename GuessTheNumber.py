import random 

def guess (x): 
    random_number = random.randint(1, x)
    guess = 0
    while guess != random_number: 
        guess = int(input(f'Guess a number between 1 and {x}: '))
        if guess < random_number:
            print("Sorry, guess again.Too Low.")
        elif guess > random_number:
            print("Sorry,guess again.Too High.")
            
    print(f'yay, congrats, You have guessed the number {random_number} correctly!')
    
# The program written above is the game of number guessing by user.
# What you have to do is write guess( 10,100,etc) for your desired limit in last.



                     
            

def computer_guess(x):
    low = 1
    high = x
    feedback = ''
    while feedback != 'c': 
        if low != high:
            guess = random.randint(low, high)
        else:
            guess = low    # could also be very high bcz low = high
        feedback = input(f'Is {guess} too high (H), too low (L), or correct (C)??').lower()
        if feedback == 'h':
            high = guess - 1
        elif feedback == 'l':
            low = guess + 1
            
        print(f'yay, the computer guessed your number, {guess}, correctly!')

computer_guess(100)

# This program is the game of guessing number by the computer.