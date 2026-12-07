#Write a function that checks with re if the password is strong 
#Strong Password must contain:
#Minimum 8 letters----------
#Capital and small letters------
#at least 1 digit-------
import re 
password = input('Give me a password\n')
def passregex(text):

    if len(text) >= 8:
        passchecker = re.search(r'[A-Z]{1,}',text)
        passchecker1 = re.search(r'[a-z]{1,}',text)
        passchecker2 = re.search(r'\d{1,}',text)
       #passchecker3 = re.search(r'[!@#$%^&*()_+-=|\{}[]"';:,.<>/?]{1,}',text)
        if passchecker and passchecker1 and passchecker2: # and passchecker3
            print('Valid Password')
        else:
            print('Invalid Password.\nDidn\'t meet requirments ' )
    else:
        print('Password to short')

print(passregex(password))