#in list the value is taken as a refrence 
spam = [1,2,3,4,5]
x = spam
spam[1] = 'Azooz'
print(x,spam)
#SO here even though i didn't change the value of x it still got altered
#When i only changed the value of spam 

#so no need to use a return to use the value
# 
# for example LINE 13 

def game(fav):
    fav.append('Batman')

gameName = [1,2,3]
game(gameName)
print(gameName)