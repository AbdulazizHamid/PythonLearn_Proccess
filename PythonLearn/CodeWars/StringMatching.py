#Complete the solution so that it returns true 
#if the first argument(string) passed in ends with the 2nd argument (also a string).


def solution(text, ending):
    i = 1
    if len(ending) > len(text):
        return False
    while i <=len(ending):
        icounter = 0
        icounter += i
        i+=1
        if text[-icounter] == ending[-icounter]:
            matching_string = True
        else:
            return False
    return matching_string



print(solution('ails','Fails'))
print(solution('azooz','zoz'))
print(solution('Hamid','id'))