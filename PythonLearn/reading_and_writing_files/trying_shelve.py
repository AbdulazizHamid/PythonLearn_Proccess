import shelve
shelfFile = shelve.open('mydata')
cats = ['Tai lung','Tiger','Cheeta']
shelfFile['cats'] = cats
shelfFile.close()
print(cats)
#It is the same as dictionary however it won't get deleted when you close python

