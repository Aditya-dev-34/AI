START=(1,2,3,0,4,6,7,5,8)
GOAL=(1,2,3,4,5,6,7,8,0)

def neighbors(s):
    zero=s.index(0);r,c=divmod(zero,3)
    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr,nc=r+dr,c+dc
        if 0<=nr<3 and 0<=nc<3:
            t=list(s);j=nr*3+nc;t[zero],t[j]=t[j],t[zero]
            yield tuple(t)

def show(path):
    if path is None:print('No solution');return
    for step,s in enumerate(path):
        print('Step',step)
        for i in (0,3,6):print(*s[i:i+3])
        print()
    print('Moves:',len(path)-1)

def dfs(start=START,goal=GOAL,max_depth=20):
    stack=[(start,[start])];visited=set()
    while stack:
        state,path=stack.pop()
        if state==goal:return path
        if len(path)>max_depth+1 or state in visited:continue
        visited.add(state)
        for neighbor in neighbors(state):
            if neighbor not in visited:
                stack.append((neighbor,path+[neighbor]))
    return None

if __name__=='__main__':show(dfs())
