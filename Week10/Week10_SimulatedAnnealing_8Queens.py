import math
import random

def cost(state):
    return sum(state[i]==state[j] or abs(state[i]-state[j])==j-i
               for i in range(len(state)) for j in range(i+1,len(state)))

def random_state(n):return [random.randrange(n) for _ in range(n)]

def neighbor(state):
    new=state[:];n=len(new);col=random.randrange(n)
    possible=[r for r in range(n) if r!=new[col]]
    new[col]=random.choice(possible)
    return new

def anneal(n=8,max_restarts=20):
    for attempt in range(max_restarts):
        state=random_state(n);temperature=30.0
        while temperature>0.001:
            current=cost(state)
            if current==0:return state
            nxt=neighbor(state);delta=current-cost(nxt)
            if delta>0 or random.random()<math.exp(delta/temperature):state=nxt
            temperature*=0.995
        if cost(state)==0:return state
    return None

def board(state):
    for row in range(len(state)):
        print(' '.join('Q' if state[col]==row else '.' for col in range(len(state))))

if __name__=='__main__':
    answer=anneal()
    if answer is None:print('No solution found within restart limit')
    else:
        print('Solution:',answer,'Cost:',cost(answer));board(answer)
