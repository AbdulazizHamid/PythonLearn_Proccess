while True:
    print('What is your Name?')
    name = input()
    if name != 'Azooz':
        continue #if the name is not Azooz it will ask the name again
                 #So it will skip and go back the beginning of the loop
    print('Since you are Azooz what is the password')
    pswrd = input()
    if pswrd == '0270':
        break
print('Access Granteded')

