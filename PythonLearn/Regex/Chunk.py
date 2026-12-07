def isPhoneNumber(text):
    if len(text) != 12:
        return False
    for i in range(0,3):
        if not text[i].isdecimal():
            return False
    if text[3] != '-':
        return False
    for i in range(4,7):
        if not text[i].isdecimal():
            return False
    if text[7] != '-':
        return False
    for i in range(8,12):
        if not text[i].isdecimal():
            return False
    return True
message = 'My Phone number is 050-187-2603 call me tommorow and the office number is ' \
'054-511-8801'

for i in range(len(message)):#each iteration a 12 character string will be passed to the function
    Possible_Phone_Number = message[i:i+12] # Makes the loop starts and finish on index 12
    #passing 12 characters in isPhoneNumber will return the phone number cuz of the condition
    #if isphonenumber....
    if isPhoneNumber(Possible_Phone_Number):
        print('Phone Number found on the message:' +Possible_Phone_Number)
print('Done')

