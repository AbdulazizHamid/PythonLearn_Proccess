import re

batregex = re.compile(r'Bat(wo)*man')#wo and * means 0 or more instance of what is in () here wo
mo1 = batregex.search('My favourite Hero is Batman and Bat is just a metaphor')#only will print Batman
print(mo1.group())

mo2 = batregex.search('Their is no such a hero named Batwoman')

print(mo2.group())

batregex = re.compile(r'Bat(wo)+man')# here we will need at least one wo in the word to print

mo3 = batregex.search('WonderWoman and Batwoman could be a great duo')
# if i change the string to BatWoman for example ill get an error 0 instances of wo
print(mo3.group())

