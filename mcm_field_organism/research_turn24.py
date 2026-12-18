"""Local post-contact turnover, four-node ring only."""
from dataclasses import replace
from math import fsum


def book(edge, x, y):
    return replace(edge, forward=edge.forward-x, reverse=edge.reverse-y,
                   refractory=edge.refractory+x+y)


def turnover(mode, prior, cue, end, delta, selected, values, b):
    if mode not in ('base','Z','G') or len(values) not in (0,2):
        raise ValueError('invalid mode or observation')

    def weights(state):
        return {(i,j):v for e in state.edges for i,j,v in
                ((e.first,e.second,e.forward),(e.second,e.first,e.reverse))}

    q, old, regular = map(weights,(cue,prior,end))
    g = {ij:regular[ij]-b*v for ij,v in q.items()}
    neighbors = {i:[j for r,j in q if r==i] for i in delta}

    def flow(i,j):
        return old[i,j]*sum(max(0.,max(s*delta[i],0.)-max(s*delta[j],0.))
                            for s in (1,-1))

    x = {}
    for (i,j),v in q.items():
        k, = (r for r in neighbors[i] if r!=j)
        cap = (1-b)*b*v
        amount = 0.
        if flow(i,j)>flow(i,k):
            if (mode=='Z' and selected==j and tuple(values)==(0.,0.)
                    and abs(delta[i])>fsum(abs(delta[r]) for r in neighbors[j])/2):
                amount = cap
            if mode=='G':
                amount = min(cap,g[i,k])
        if not (0<=amount<=cap<=b*v and g[i,j]>=0):
            raise ArithmeticError('transfer bounds')
        if g[i,j] and (not any(values) or selected!=j):
            raise ArithmeticError('unobserved acquisition')
        x[i,j] = amount
    edges = tuple(book(e,x[e.first,e.second],x[e.second,e.first]) for e in end.edges)
    return replace(end,edges=edges),x,g
