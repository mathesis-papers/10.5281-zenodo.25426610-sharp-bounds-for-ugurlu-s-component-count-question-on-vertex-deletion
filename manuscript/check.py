"""Finite examples for fixed-budget objective transfer. Run with Python 3.10+."""
from itertools import combinations
from math import comb

def profiles(edges, b):
    n = max(max(edge) for edge in edges) + 1
    adj = [0]*n
    for x,y in edges:
        adj[x] |= 1 << y
        adj[y] |= 1 << x
    for cut in combinations(range(n), b):
        unseen = (1 << n)-1-sum(1 << x for x in cut)
        parts = []
        while unseen:
            todo = unseen & -unseen
            size = 0
            while todo:
                bit = todo & -todo
                unseen ^= bit
                size += 1
                todo = ((todo ^ bit) | adj[bit.bit_length()-1]) & unseen
            parts.append(size)
        yield cut, sorted(parts,reverse=True)

def check(edges,b,maximum,balanced,hubs=None):
    n = max(max(edge) for edge in edges)+1
    best = [-1]*3
    winners = [[],[],[]]
    for cut,parts in profiles(edges,b):
        scores = (len(parts)-1,comb(n,2)-sum(comb(c,2) for c in parts),n-parts[0])
        for j,s in enumerate(scores):
            if s>best[j]:
                best[j]=s
                winners[j]=[]
            if s==best[j]:
                winners[j].append((cut,parts))
    assert best[0]==maximum
    assert all(p==balanced for group in winners[1:] for _,p in group)
    if hubs:
        assert [c for c,_ in winners[0]]==[hubs]
        assert len(winners[1])==len(winners[2])==1
    print(n,b,comb(n,b),best,list(map(len,winners)))

def tree(b,k,q):
    n=(b+1)*q+b
    m=n-b*k
    edges=[(i,i+1) for i in range(m-1)]
    hubs=tuple(range(1,2*b,2))
    edges.extend((h,m+k*i+j) for i,h in enumerate(hubs) for j in range(k))
    check(edges,b,b*(k+1),[q]*(b+1),hubs)

def strip(b,d,L):
    width=4*L+1
    edges=[]
    for i in range(b):
        a=i*width
        edges.extend((a+j,a+j+1) for j in range(width-1))
        for side in range(2):
            hub=b*width+(2*i+side)*d
            edges.append((a+side*(width-1),hub))
            edges.extend((hub,hub+j) for j in range(1,d))
        if i+1<b:
            for j in range(i%2,4*L,2):
                x=a+j+int(j>=2*L)
                edges.append((x,x+width))
    check(edges,b,b*(d-1),[b*(2*L+d)]*2)

print('n b cuts maxima(NC,PC,LCC) numbers-of-optimizers')
for args in [(2,1,12),(2,3,20),(3,1,18)]:
    tree(*args)
for args in [(2,3,9),(2,4,11),(3,3,5)]:
    strip(*args)
count=0
for n in range(3,13):
    for b in range(2,n):
        for cycle in (False,True):
            edges=[(i,i+1) for i in range(n-1)]
            if cycle:
                edges.append((0,n-1))
            m=min(n-b,b+1-int(cycle))
            q,r=divmod(n-b,m)
            assert any(parts==[q+1]*r+[q]*(m-r) for _,parts in profiles(edges,b))
            count+=1
print(count,'path and cycle cases with a maximal balanced profile')
