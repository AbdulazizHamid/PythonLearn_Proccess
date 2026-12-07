favGames = []
while True:
    print('Give me a list of your favourite games ' +str(len(favGames)+1) , 'Or type nothing to exit')
    game = input()
    if game == '':
        break
    favGames = favGames +[game]# this adds the game inside the list, btw the game is also a list 
#so we add to concatenate
for game in favGames:
    print('' +game)
    
