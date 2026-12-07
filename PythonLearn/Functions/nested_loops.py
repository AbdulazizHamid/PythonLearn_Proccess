list = [50 , 40 , 10 , 30]
# print(list)
for i in range (len(list)):
    for j in range(i+1 , len(list)):
        #You can get what happend within i and j by print(i,j)
        # since i is 0 and len(list is 4) this loops happens a lot
        #when i = 0 2nd loop will get incremented until len(list) then i will get to 1 repeat
        #so the second loops loops more than the first loop 
        if list[i] > list[j]:           #50 > 40 
            t = list[i]                 #store 50 in t
            list[i] = list[j]           #store 40 in first index    
            list[j] = t                 #store the value of t(max) in the list[j]
            
print(list)

            
  




