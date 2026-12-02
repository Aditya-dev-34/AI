def display(board):
    for row in range(3):
        print(' | '.join(board[row*3:row*3+3]))
        if row<2: print('--+---+--')

def winner(board,p):
    lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    return any(all(board[i]==p for i in line) for line in lines)

def main():
    board=[' ']*9;player='X'
    while True:
        display(board)
        try:
            pos=int(input(f'{player}, choose a cell (1-9): '))-1
        except ValueError:
            print('Enter a number.');continue
        if pos not in range(9) or board[pos]!=' ':
            print('Invalid move.');continue
        board[pos]=player
        if winner(board,player):
            display(board);print(player,'wins!');break
        if ' ' not in board:
            display(board);print('Draw');break
        player='O' if player=='X' else 'X'

if __name__=='__main__':main()
