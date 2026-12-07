board = {'TopLeft':'','TopMiddle':'','TopRight':'',
         'MiddleLeft':'','MiddleMiddle':'','MiddleRight':'',
         'BottomLeft':'','BottomMiddle':'','BottomRight':''}

def printBoard(x):
    print(board['TopLeft'],'|',board['TopMiddle'],'|',board['TopRight'])
    print('-+- -+-')
    print(board['MiddleLeft'],'|',board['MiddleMiddle'],'|',board['MiddleRight'])
    print('-+- -+-')
    print(board['BottomLeft'],'|',board['BottomMiddle'],'|',board['BottomRight'])

turn = 'X'

for i in range(9):
    printBoard(board)
    print('Turn for ' +turn)
    move = input()
    board[move] = turn
    if turn == 'X':
        turn = 'O'
    else: turn ='X'
printBoard(board)

