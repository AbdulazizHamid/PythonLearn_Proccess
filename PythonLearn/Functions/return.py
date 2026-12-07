import random
def getAnswer(AnswerNumber):
    if AnswerNumber == 1:
        print('Passed perfectly')
    elif AnswerNumber == 2:
        print('Passed')
    elif AnswerNumber == 3:
        print('Barely Passed')
    elif AnswerNumber == 4:
        print('Failed')
print(getAnswer(random.randint(1,4)))# This line will return None in the terminal
#Because print returns nothing , null aka None in py which could be useful when
#when you need to store something that won’t be confused for a real value in a variable
print('dog' , 'cat', 'mice', sep=',')#This will seperate them with , 