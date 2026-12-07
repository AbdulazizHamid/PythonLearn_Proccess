"""def spam(dividedby):
    if dividedby == 0: 
        print("can't divide by 0")
    else:
        return 42 / dividedby
print(spam(7))
print(spam(2))
print(spam(0))
print(spam(42))"""
def spam(dividedby):
    return 42 / dividedby
try:# it is out of the scope of spam TAKE CARE
    print(spam(7))
    print(spam(0))
    print(spam(2))
    print(spam(42))
except ZeroDivisionError:
    print('Invalid division')

#The key diff between the if and try and clause is after compiler 
#enters the exception he will not go back to try unless the fn calls
#are outside the try scope
#calls


    