import heapq
from itertools import count

START=(2,8,3,1,6,4,7,0,5)
GOAL=(1,2,3,8,0,4,7,6,5)

def misplaced(state,goal):
    return sum(a!=0 and a!=b for a,b in zip(state,goal))

def manhattan(state,goal):
    positions={tile:divmod(i,3) for i,tile in enumerate(goal)}
    return sum(abs(i//3-positions[t][0])+abs(i%3-positions[t][1])
               for i,t in enumerate(state) if t!=0)

def neighbors(state):
    zero=state.index(0);r,c=divmod(zero,3)
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr,nc=r+dr,c+dc
        if 0<=nr<3 and 0<=nc<3:
            other=nr*3+nc;new=list(state)
            new[zero],new[other]=new[other],new[zero]
            yield tuple(new)

def astar(start,goal,heuristic):
    serial=count();heap=[(heuristic(start,goal),next(serial),0,start)]
    distance={start:0};parent={start:None}
    while heap:
        f,_,g,state=heapq.heappop(heap)
        if g!=distance[state]:continue
        if state==goal:
            path=[]
            while state is not None:
                path.append(state);state=parent[state]
            return path[::-1]
        for nxt in neighbors(state):
            ng=g+1
            if ng<distance.get(nxt,float('inf')):
                distance[nxt]=ng;parent[nxt]=state
                heapq.heappush(heap,(ng+heuristic(nxt,goal),next(serial),ng,nxt))
    return None

if __name__=='__main__':
    for name,h in [('Misplaced Tiles',misplaced),('Manhattan Distance',manhattan)]:
        print('\n',name)
        path=astar(START,GOAL,h)
        if path:
            for g,state in enumerate(path):
                print('g=',g,'h=',h(state,GOAL),'f=',g+h(state,GOAL))
                for i in (0,3,6):print(*state[i:i+3])
                print()
            print('Total moves:',len(path)-1)
