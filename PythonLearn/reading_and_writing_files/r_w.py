hellofile = open('C:\\Users\\azooz\\hello.txt','r')#Read
hellofile = open('C:\\Users\\azooz\\hello.txt','w')#Write
Sonnet = open('C:\\Users\\azooz\\sonnet29.txt')

print(Sonnet.readlines())
Sonnet = open('C:\\Users\\azooz\\sonnet29.txt','w')
print(Sonnet.write('I Just overwritten the whole file !'))
Sonnet = open('C:\\Users\\azooz\\sonnet29.txt','a')
Sonnet.write('Now am just adding text next to the overwritten shit')
hellofile.close()
Sonnet.close()


