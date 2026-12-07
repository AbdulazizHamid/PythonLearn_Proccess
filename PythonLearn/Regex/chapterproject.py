import pyperclip , re
phoneRegex = re.compile(r'''(
(\d{3}|\(\d{3}\))?              # area code ,group 1 
(\s|-|\.)?                      # separator ,group 2 
(\d{3})                         # first 3 digits ,group 3
(\s|-|\.)                       # separator ,group 4
(\d{4})                         # last 4 digits, group 5
(\s*(ext|x|ext.)\s*(\d{2,5}))?  # extension
)''', re.VERBOSE)

emailregex = re.compile(r'''(
[a-zA-Z0-9._%+-]+               #UserName
@                               #@ Symbol
[a-zA-Z0-9.-]+                  #Domain name
(\.[a-zA-Z]{2,4})                  
)''',re.VERBOSE)
text = str(pyperclip.paste())
matches = []
for groups in phoneRegex.findall(text):
    phoneNum = '-'.join([groups[1],groups[3],groups[5]])
    if groups[6] != '':
        phoneNum += ' x' + groups[6]
    matches.append(phoneNum)
for groups in emailregex.findall(text):
    matches.append(groups[0])

if len(matches) > 0:
    pyperclip.copy('\n'.join(matches))
    print('Copied to clipboard')
    print('\n'.join(matches))

else :
    print('No phone number nor email where found')
