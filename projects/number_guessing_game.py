#Number guessing game
import random

number_to_guess = random.randint(1, 100)
while True:
    try:
        guess = int(input('guess the number btw 1-100: '))
        if guess < number_to_guess:
           print('Too low!')
        elif guess > number_to_guess:
           print('Too high!')
        else:
            print('congratulations! you guesed correctly')
            break
    except ValueError:
        print('please enter a valid number')
