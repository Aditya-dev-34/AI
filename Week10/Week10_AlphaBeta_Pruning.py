def alpha_beta(node,alpha,beta,maximizing):
    if isinstance(node,int):
        print('Visited leaf:',node);return node
    if maximizing:
        best=float('-inf')
        for i,child in enumerate(node):
            value=alpha_beta(child,alpha,beta,False)
            best=max(best,value);alpha=max(alpha,best)
            if alpha>=beta:
                print('Pruned:',node[i+1:]);break
        return best
    best=float('inf')
    for i,child in enumerate(node):
        value=alpha_beta(child,alpha,beta,True)
        best=min(best,value);beta=min(beta,best)
        if alpha>=beta:
            print('Pruned:',node[i+1:]);break
    return best

TREE=[[[10,9],[14,18]],[[5,4],[50,3]]]
if __name__=='__main__':
    print('Root MAX value:',alpha_beta(TREE,float('-inf'),float('inf'),True))
