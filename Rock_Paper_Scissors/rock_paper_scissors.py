import random

print('===================')
print('ROCK PAPER SCISSORS')
print('===================')

choices = ['✊', '🤚', '✌️']

print('1) ✊')
print('2) 🤚')
print('3) ✌️')

player = int(input('Pick a number: '))
computer = random.randint(1, 3)

if player in [1, 2, 3]:
    print(f'You chose: {choices[player-1]}')
    print(f'Computer chose: {choices[computer-1]}')

    if player == computer:
        print('You tied.')
    elif (player == 1 and computer == 3) or \
         (player == 2 and computer == 1) or \
         (player == 3 and computer == 2):
        print('You win.')
    else:
        print('You lose.')
else:
    print('Wrong input.')

