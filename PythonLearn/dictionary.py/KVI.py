#dictionary unlike lists are defined with {} and have no order so you can't 
#cut them in half 
spam = {'name':'Azooz', 'age':21 , 'university':'UOJ'}
print(spam['name'])#it should be in quotes since it is not a variable

print('Please give me your name')
name = input()
if name in spam.values():
    #the .values makes it check the value otherwise it will check the
    #given name as a key
    print('Your name is '+spam['name'])
else:
    print('The name is not found on the dictionary')

for k in spam.keys():#The k(any variable doesn't matter) will hold each key in turn 
    print(k)#unlike normal for loops we initials at zero and increment
for v in spam.values():#SAME HERE
    print(v,'VALUES')

for i in spam.items():#SAME HERE
    print(i,'ITEMS')

#we can check the key and valuse with get() instead of in or not in

print('Your age is ' +str(spam.get('age ',0)))# 0 is the return value 
#will be printed if the key or value doesn't exist
print('Your age is '+str(spam.get('OlderAge',25)))
