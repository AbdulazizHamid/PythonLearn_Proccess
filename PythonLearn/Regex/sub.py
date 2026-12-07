import re 
namesregex = re.compile(r'Agent \w+')
print(namesregex.sub('CENSORED' , 'Agent smith just killed Agent will'))
