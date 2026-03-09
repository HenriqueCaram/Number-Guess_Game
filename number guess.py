import random

def guess_game():
    random_number = random.randint(1, 10)
    attempts = 0
    guess = None
    guesses = 5

    print('---Guessing game(NUMBERS EDITION!)---')
    print('You can guess form 1 to 10.')
    print('But you will only have 5 tries, not hard but not easy.')
    print('Good luck...\n')

    while True:

        try:

            guess_input = input('\nEnter your guess: ')
            guess = int(guess_input)
            attempts += 1

            if attempts == guesses:
                print(f'\nYOU FAILED! The number was {random_number}.')
                print('Try again to get ir right this time! If you can...')
                break

            elif guess < random_number:
                print('Too low, try higher!')

            elif guess > random_number:
                print('Too high, try lower!')

            elif guess == random_number:
                print(f'You got it right! The number was {random_number}.')
                print('Play again at any time!')
                break

        except ValueError:
            print('Invalid input. Please enter a valid number.')
            continue

if __name__ == '__main__':
    guess_game()