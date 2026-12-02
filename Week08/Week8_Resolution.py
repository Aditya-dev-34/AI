# Resolution of the case-study CNF clauses along a valid refutation proof.
def lit(positive,predicate,*args):return (positive,predicate,tuple(args))
def is_var(value):return isinstance(value,str) and value.startswith('?')
def apply(term,subs):
    while is_var(term) and term in subs:term=subs[term]
    return term

def unify_args(xs,ys):
    if len(xs)!=len(ys):return None
    subs={}
    for a,b in zip(xs,ys):
        a=apply(a,subs);b=apply(b,subs)
        if a==b:continue
        if is_var(a):subs[a]=b
        elif is_var(b):subs[b]=a
        else:return None
    return subs

def resolve(c1,c2):
    for i,(s1,p1,a1) in enumerate(c1):
        for j,(s2,p2,a2) in enumerate(c2):
            if s1==s2 or p1!=p2:continue
            sub=unify_args(a1,a2)
            if sub is None:continue
            remainder=c1[:i]+c1[i+1:]+c2[:j]+c2[j+1:]
            result=[]
            for sign,pred,args in remainder:
                literal=(sign,pred,tuple(apply(a,sub) for a in args))
                if literal not in result:result.append(literal)
            return result,sub
    return None,None

def show(clause):
    if not clause:return '{}'
    return ' v '.join(('' if sign else '~')+p+'('+', '.join(args)+')' for sign,p,args in clause)

C1=[lit(False,'Food','?x'),lit(True,'Likes','John','?x')]
C4=[lit(False,'Eats','?p','?y'),lit(True,'Killed','?p'),lit(True,'Food','?y')]
C5=[lit(True,'Eats','Anil','Peanuts')]
C6=[lit(True,'Alive','Anil')]
C9=[lit(False,'Alive','?k'),lit(False,'Killed','?k')]
C10=[lit(False,'Likes','John','Peanuts')]

if __name__=='__main__':
    result=C10
    for i,other in enumerate([C1,C4,C5,C9,C6],1):
        result,sub=resolve(result,other)
        if result is None:
            print('Failed at step',i);break
        print(f'Step {i}: {show(result)} substitution={sub}')
    print('Query proved:',result==[])
