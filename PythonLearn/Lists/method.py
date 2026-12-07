#methods same as functions but they are called on value
#each data type has its methods for example list have index() method
#the method comes after the dot
name = ['azooz','hamid','albakri','hamid']
print(name.index('hamid'))# it will give back the index of the called value

# it will only print 1 not 1,3 cuz it prints only the first index that comes
name.append('Abdulaziz')
name.insert(0,'Noura')
name.remove('albakri')
#these methods don't return a value it is none so don't use it as storage
#it is used for the line of code not the entire program
print(name)


