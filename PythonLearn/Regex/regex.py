import re
Possible_Phone_Number = re.compile(r'\d{3}-\d{3}-\d{4}')
#{4} if it got changed to {5} an error will happen cuz in the string their is no such 5 digits 
#but if {3} it will work and give 050-187-260

#mo stand for match object a generic name to use while using re 
mo = Possible_Phone_Number.search('Hello my name is Abdulaziz Hamid Albakri, 21 years old ' \
'Studying Software engineer. On my last year now... My phone number is 050-187-2603.' \
'Forget to mention I study in Jeddah University')
print('Found Phone number :'+mo.group())
