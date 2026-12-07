
def solution(number):
    i = 1
    multiples = 0
    if number < 0:
        return 0

    while i < number:
 
        if i % 3 == 0 or i % 5 == 0:   
            multiples +=i 
            
        i+= 1
    
    print(multiples)
        
x = 200
solution(x)