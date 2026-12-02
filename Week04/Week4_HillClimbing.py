def cost(state):
    return sum(state[i]==state[j] or abs(state[i]-state[j])==j-i
               for i in range(len(state)) for j in range(i+1,len(state)))

def board(state):
    for r in range(len(state)):
        print(' '.join('Q' if state[c]==r else '.' for c in range(len(state))))

def hill_climbing(initial):
    current=initial[:];step=0
    while True:
        current_cost=cost(current)
        print('Step',step,'State',current,'Cost',current_cost)
        board(current)
        if current_cost==0:return current
        options=[]
        for i in range(len(current)):
            for j in range(i+1,len(current)):
                nxt=current[:];nxt[i],nxt[j]=nxt[j],nxt[i]
                options.append((cost(nxt),i,j,nxt))
                print('swap',i,j,'state',nxt,'cost',cost(nxt))
        best_cost,i,j,best=min(options,key=lambda x:x[:3])
        if best_cost>=current_cost:
            print('Local minimum');return None
        print('Selected:',(i,j));current=best;step+=1

if __name__=='__main__':
    print('Solution:',hill_climbing([3,1,2,0]))
