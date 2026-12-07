#Functions takes a string and does the same as strip()
#If another argument was passed the characters specified in the 2nd argument will be removed
import re 
x = input('Exclude\n')
word = input('Put in a word with spaces before and after \n')
def sub_del_whitespace(x,word):
    if x == '':
        del_whitespace = re.sub(r'^\s+','',word)

        del_whitespace2 = re.sub(r'\s+$','',del_whitespace)
        print(del_whitespace2)
    else:
        #del_whitespace = re.sub(rf'^\{x}+','',word)
        #del_whitespace2 = re.sub(rf'\{x}+$','',del_whitespace)

        del_whitespace = re.sub(rf'^{re.escape(x)}+','',word)
        del_whitespace2 =re.sub(rf'{re.escape(x)}+$','',del_whitespace)
        print(del_whitespace2)

sub_del_whitespace(x,word)





