example = [1,2,3,4,5,6,7,'azooz']
for i in example :
#the i works with the INDEX not the values so it will print all values
    print(i)
#but its better to use the len() function
#like this we get the index and the values with 

for i in range(len(example)):
    print(str(i),example[i])

if 'azooz' in example:
    print('azooz is in the list')

if 'hamid' not in example:
    print('Hamid is not in the list')

#assigning multiple values
cat = ['Black','Tailung','Fat']
color,name,size = cat

print(name)
