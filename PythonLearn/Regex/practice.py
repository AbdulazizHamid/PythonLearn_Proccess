import re
pin = input('Type in your pin: ')
def validate_code(code):
    #your code here
    Check_Pin =re.search('^1|^2|^3', code)
    if Check_Pin:
        return True
    else:
        return False
print(validate_code(pin))