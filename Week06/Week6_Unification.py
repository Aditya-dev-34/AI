# Variables start with ?; compound terms are tuples: ('Predicate', arg1, ...)
def is_var(t):return isinstance(t,str) and t.startswith('?')

def substitute(t,theta):
    if is_var(t) and t in theta:return substitute(theta[t],theta)
    if isinstance(t,tuple):return (t[0],)+(tuple(substitute(v,theta) for v in t[1:]))
    return t

def occurs(v,t,theta):
    t=substitute(t,theta)
    return t==v or (isinstance(t,tuple) and any(occurs(v,x,theta) for x in t[1:]))

def unify(x,y,theta=None):
    if theta is None:theta={}
    x=substitute(x,theta);y=substitute(y,theta)
    if x==y:return theta
    if is_var(x):
        if occurs(x,y,theta):return None
        return {**theta,x:y}
    if is_var(y):
        if occurs(y,x,theta):return None
        return {**theta,y:x}
    if isinstance(x,tuple) and isinstance(y,tuple) and len(x)==len(y) and x[0]==y[0]:
        for a,b in zip(x[1:],y[1:]):
            theta=unify(a,b,theta)
            if theta is None:return None
        return theta
    return None

def show(t):
    return str(t[0])+'('+', '.join(map(show,t[1:]))+')' if isinstance(t,tuple) else str(t)

if __name__=='__main__':
    a=('Eats','?x','Apple');b=('Eats','Riya','?y')
    theta=unify(a,b)
    print('Expressions:',show(a),'and',show(b))
    print('Substitution:',theta)
    print('Unified:',show(substitute(a,theta)) if theta is not None else 'Failed')
