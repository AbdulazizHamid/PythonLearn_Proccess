"""import random #,os,math >>> if we want to add more than one library
for i in range(1,5):
    print(random.randint(1,10))#The values passed here (random int between 1 to 10)"""
import sys
while True:
    print('Please enter exit to exit')
    response = input()
    if response == 'exit':
        sys.exit()# Instead of something to happen in this block you can just exit 
    print('You typed ' +response)    
