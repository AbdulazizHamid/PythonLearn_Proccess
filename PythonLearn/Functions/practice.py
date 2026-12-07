import sys
def collatz(number):
    if number % 2 == 0:
        result = int(number) // 2 
        print(result)
        x == result
        return result
    elif number % 2 == 1:
        result = int(number)*3+1
        print(result)
        return result
print('Give me an integer')
try:
    x = int(input())

except ValueError:
    print('Invalid integer')

while x != 1:
    x = collatz(x)
while x == 1:
    print(x)
    sys.exit()



