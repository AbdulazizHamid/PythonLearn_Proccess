import re
vowelrecoginzer = re.compile(r'[aeiou]',re.I)#re.I means ignore lowercase
mo = vowelrecoginzer.findall('My name is Abdulaziz Hamid Albakri and am a student in Jeddah Uni' \
'at 21 Years old Studying Software Engineer')
print(mo)
#no need to group when using findall method

vowelrecoginzer = re.compile(r'[^aeiou]',re.I)# ^ means "NOT" when written in []
mo = vowelrecoginzer.findall('My name is Abdulaziz Hamid Albakri and am a student in Jeddah Uni' \
'at 21 Years old Studying Software Engineer')
print(mo)

#here it meant string must begin with Hello
beginswithHello = re.compile(r'^Hello')
mo = beginswithHello.findall('Hello guys')
print(mo)

email_recognizer = re.compile(r'[a-zA-Z0-9]+@gmail\.com')
mo = email_recognizer.findall('My main email is azoozalbakri79@gmail.com while my secondary is ' \
'abdalazizalbakri97@gmail.com')
print(mo)

