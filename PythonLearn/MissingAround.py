import sys
health = 10
print('We will play a game, you start with 10 health and try to find the hidden treasure ')
yes_or_no = input('Do you want to play? ')
if yes_or_no.lower() == 'yes':
    print('Great, Have Fun!')
else :
    print('cya...')
    sys.exit()

name = input('What is your name ? ')
age = int(input('How old are you? '))

if age >= 18:
    ans = input('left or right? - (left/right)')
    if ans.lower() == 'left':
        ans = input('you have found a lake swim or go around? - (swim/around)')
        if ans.lower() == 'swim':
            print('You found the treasure you won!')
    elif ans.lower() == 'right':
        print('You found a bear and he took 5 hearts from you ')
        health -= 5
        print('Your health' ,health ,'hearts')
        ans = input('Fight the bear or run? - (bear fight / run)')
        if ans.lower() == 'bear fight':
            health -= 5
            print('gg the bear killed you! ', health ,' HEARTS LEFT')
        elif ans.lower() == 'run':
            health -= 5
            print('The bear followed you and ate you you lost ', health ,' Hearts LEFT')
    else :
        print('INVALID RESPONSE, RETRY LATER')
else: 
    print('You are underage :(')
    sys.exit()
