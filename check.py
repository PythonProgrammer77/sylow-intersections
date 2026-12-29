"""Independent finite arithmetic checks for the dimension-three theorem."""
from itertools import product,combinations
def factors(n):
    a={}
    for p in range(2,n+1):
        if n%p==0:a[p]=1
        while n%p==0:
            a[p]*=p
            n//=p
        if n==1:break
    return a
for r in range(3,53,2):
    if r not in factors(r) or r==7:continue
    a,b,c=map(factors,[r-1,r+1,r*r+r+1])
    if len(a)==1:lo=(r-1)**2
    elif r%4==1:lo=(r-1)**2*(r-1-a[2])
    elif len(b)==1:lo=(r-1)*(r*r-1)//2
    else:lo=(r-1)**2*(r+1-b[2])
    loss=0
    for p in (a.keys()|b.keys()|c.keys())-{2}:
        if p in a:
            loss+=r**3-(r-1)**3
            if p==3:loss+=a[p]**2*(r-1)
        elif p in b:loss+=r
        else:loss+=1
    print(r,lo,loss,lo-loss)
    assert lo>loss

# Every affine graph z=ax+by+c not identically zero. Delete an arbitrary
# pair of lines, which is at least as severe as deleting two intersecting axes.
P=list(product(range(7),repeat=2))
def mask(pred):return sum(1<<i for i,(x,y) in enumerate(P) if pred(x,y))
lines=set()
for a,b,c in product(range(7),repeat=3):
    if a or b:lines.add(mask(lambda x,y:(a*x+b*y+c)%7==0))
assert len(lines)==56
deletions=[a|b for a,b in combinations(lines,2)]
def usable(x,y,z):
    return bool(x*y*z and len({pow(u,3,7) for u in (x,y,z)})>1)
low=49
for a,b,c in product(range(7),repeat=3):
    if a==b==c==0:continue
    good=mask(lambda x,y:usable(x,y,(a*x+b*y+c)%7))
    low=min(low,min((good&~m).bit_count() for m in deletions))
print('r=7 planes',7**3-1,'line pairs',len(deletions),'minimum',low)
assert low>=3
print('PASS')
