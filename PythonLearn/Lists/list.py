spam =['azooz','hamid']
print(spam)
print(spam[1])
print(spam[-1])#Prints last value and -2 prints the one before it

spam2 =[['one','two'],[1,2]]

print(spam2[0][1])#First index is for which matrix
                  #The other is the value stored in the matrix

spam3 = ['azooz','siraj','zmov','3a9m','ali']
print(spam3[0:4])#prints from index one until the last index without the last one 
#[:4] and [5:] are valid and means first or last index 
#[:] means all 
print(len(spam3))

spam3[0] = 'Hamid'
print(spam3[0]) #azooz will become Hamid

del spam3[2]#del the value in the index
print(spam3)

spam4 = (['azooz']+['hamid'])*2#concatenate and Multiplication
print(spam4)




