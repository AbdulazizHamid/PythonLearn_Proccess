#We are checking the values 
def isPhoneNumber(text):
    if len(text) != 12:
        return 'Invalid Number'
    for i in range(0,3):
        if not text[i].isdecimal():
            return 'Inavalid Number'
    if text[3] != '-':
        return 'Invalid Number'
    for i in range(4,7):
        if not text[i].isdecimal():
            return 'Invalid Number'
    if text[7] != '-':
        return 'Invalid Number' 
    for i in range(8,12):
        if not text[i].isdecimal():
            return 'Invalid Number'   
    return 'Valid Phone Number : '+text 

phonenumber = '050-187-2603'
print(isPhoneNumber(phonenumber))
