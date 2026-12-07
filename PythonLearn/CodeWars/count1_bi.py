number = 1234
binary_number = bin(1234)


i = 0
sum_of_ones = 0 
index_bi_no = 0
while i < len(binary_number):
    if binary_number[index_bi_no] == '1':
        sum_of_ones+= 1
    i+=1
    index_bi_no += 1
    
print(sum_of_ones)
    
#coulve just used the count() 
#print(bin(1234).count('1'))

