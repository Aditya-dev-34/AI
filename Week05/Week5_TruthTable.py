def implies(a,b):return not a or b

def kb(m):
    p,q,r=(m[k] for k in ('P','Q','R'))
    return implies(q,p) and implies(p,not q) and (q or r)

def query(name,m):
    p,q,r=(m[k] for k in ('P','Q','R'))
    return {'R':r,'R -> P':implies(r,p),'Q -> R':implies(q,r)}[name]

def tt_check_all(name,symbols,model):
    if not symbols:
        return (not kb(model)) or query(name,model)
    symbol=symbols[0]
    return all(tt_check_all(name,symbols[1:],{**model,symbol:v}) for v in (True,False))

def tt_entails(name):return tt_check_all(name,['P','Q','R'],{})

def mark(value):return 'T' if value else 'F'

if __name__=='__main__':
    print('P Q R | Q->P P->~Q QvR | KB | R R->P Q->R')
    for p in (False,True):
        for q in (False,True):
            for r in (False,True):
                m={'P':p,'Q':q,'R':r}
                values=[p,q,r,implies(q,p),implies(p,not q),q or r,kb(m),r,implies(r,p),implies(q,r)]
                v=[mark(x) for x in values]
                print(*v[:3],'|',*v[3:6],'|',v[6],'|',*v[7:])
    for name in ('R','R -> P','Q -> R'):
        print('KB entails',name,':',tt_entails(name))
