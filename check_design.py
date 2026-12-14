"""Exact tests for Four Clifford orbits suffice, research draft 1.
FatManLean project. Written by ChatGPT. Standard Python 3.9+.
Enumerate the full stochastic Lagrangian test family, including non-graphs.
This route uses the third-moment commutant theorem, unlike the main proof.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from math import gcd
if not __debug__:
    raise RuntimeError('Assertions must be enabled.')
PERM=list(permutations(range(3)))

def spaces(p):
    # All lines of e-perp/<e> by imposing first coordinate zero after translation.
    R=range(p)
    def dot(x,y):
        return (sum(a*b for a,b in zip(x[:3],y[:3]))-
                sum(a*b for a,b in zip(x[3:],y[3:])))%p
    def line(x):
        t=next((u for u in x if u),0)
        return tuple((v*pow(t,-1,p))%p for v in x) if t else ()
    H=set()
    for a,b,c,d in product(R,repeat=4):
        v=(0,a,b,c,d,(a+b-c-d)%p)
        if not dot(v,v) and any(v): H.add(line(v))
    assert len(H)==(p+1)**2
    out={}
    for v,w in product(H,H):
        if w<=v or dot(v,w): continue
        key=frozenset([w]+[line(tuple((x+t*y)%p for x,y in zip(v,w))) for t in R])
        if key in out: continue
        rows=[tuple((i+j*x+k*y)%p for x,y in zip(v,w)) for i,j,k in product(R,repeat=3)]
        assert len(set(rows))==p**3
        out[key]=rows
    assert len(out)==2*(p+1)
    return list(out.values())

def phases(p,n):
    # Use the constant coefficient functional for the extension fields.
    # This only relabels the coefficients compared with using the field trace.
    D=p**n
    if n==1:
        cube=lambda i:i**3%p
        mult=lambda i,j:i*j%p
        phase=lambda a,x:a*cube(x)%p
    elif n==2:
        v=next(j for j in range(2,p) if pow(j,(p-1)//2,p)==p-1)
        def mult(i,j):
            x,y=i%p,i//p
            s,t=j%p,j//p
            return (x*s+v*y*t)%p+p*((x*t+y*s)%p)
        cube=lambda i:mult(i,mult(i,i))
        def phase(a,i):
            x,y=i%p,i//p
            if p==3:
                # Constant term of the INTEGER lift (a0+a1 U)(x+y U)^3, U^2=v.
                return ((a%p)*(x**3+3*v*x*y*y)+(a//p)*v*(3*x*x*y+v*y**3))%9
            return mult(a,cube(i))%p
    else:
        assert (p,n)==(3,3)
        # X^3=X+1, irreducible since t^3-t=0 in F_3.
        def mul(a,b):
            c=[0]*5
            for i,j in product(range(3),repeat=2): c[i+j]+=a[i]*b[j]
            for k in (4,3):
                c[k-2]+=c[k]
                c[k-3]+=c[k]
            return tuple(c[:3])
        def digits(x): return x%3,x//3%3,x//9
        def mult(x,y): return sum((b%3)*3**i for i,b in enumerate(mul(digits(x),digits(y))))
        cube=lambda i:mult(i,mult(i,i))
        def phase(a,i):
            b=digits(i)
            return mul(digits(a),mul(b,mul(b,b)))[0]%9
    left=set(range(1,D))
    cubes={cube(i) for i in left}
    states=[]
    while left:
        a=min(left)
        S={mult(a,x) for x in cubes}
        assert len(S)==len(cubes) and S<=left
        left-=S
        states.append([phase(a,x) for x in range(D)])
    assert len(states)==gcd(3,D-1)
    return states

def rational(bins,p):
    # Reduction by Phi_{p^e}. Input is rational iff only the constant survives.
    step=len(bins)//p
    for i in range(step):
        for j in range(int(i==0),p):
            assert bins[i+j*step]==bins[i+(p-1)*step]
    return bins[0]-bins[(p-1)*step]

def evaluation(rows,p,n,states):
    D=p**n
    mod=9 if p==3 else p
    bins=[0]*mod
    # Form all entries equal to one in R(T), without assuming T is a graph.
    if n==1:
        pairs=rows
    elif n==2:
        pairs=(tuple(i+p*j for i,j in zip(x,y)) for x,y in product(rows,repeat=2))
    else:
        pairs=(tuple(i+p*j+p*p*k for i,j,k in zip(x,y,z)) for x,y,z in product(rows,repeat=3))
    for a,b,c,d,e,f in pairs:
        for t in states: bins[(t[a]+t[b]+t[c]-t[d]-t[e]-t[f])%mod]+=1
    assert sum(bins)==D**3*len(states)
    return Q(rational(bins,p),D**3*len(states))

def run(p,n):
    D=p**n
    s=Q(D-4,D**2-4)
    states=phases(p,n)
    if D==25:
        S=[((i%5)**2*(i//5)+(i//5)**3)%5 for i in range(D)]
        I=[((i%5)**3+(i%5)*(i//5)**2+(i//5)**3)%5 for i in range(D)]
        # Compare the actual two phase arrays with the field-trace
        # representatives on page 7. Work with beta^2=2.
        def mul(v,w):
            x,y=v
            z,t=w
            return (x*z+2*y*t)%5,(x*t+y*z)%5
        def trace_cubic(a,v):
            return 2*mul(a,mul(v,mul(v,v)))[0]%5
        u=(1,1)
        for _ in range(3): u=mul(u,u)
        assert u==(2,3)
        assert S==[trace_cubic((3,0),(i//5,i%5)) for i in range(D)]
        assert I==[trace_cubic((3,3),(i%5-i//5,3*(i//5))) for i in range(D)]
        print('D=25 both trace identities and the noncube test PASS')
    perm=defects=neg=0
    tests=spaces(p)
    for T in tests:
        counts=[sum(tuple(z[i] for i in order)==z[3:] for z in T) for order in PERM]
        haar=Q(sum(x**n for x in counts),D*(D+1)*(D+2))
        defects+=int(len({z[:3] for z in T})<p**3)
        perm+=int(haar==1)
        U=evaluation(T,p,n,states)
        assert s+(1-s)*U==haar
        if (s+Q(1,100))+(1-s-Q(1,100))*U!=haar: neg+=1
        if D==25:
            v,w=evaluation(T,p,n,[S]),evaluation(T,p,n,[I])
            assert (v,w)==((1,1) if haar==1 else (Q(4,25),Q(1,25)))
            assert (16*v+11*w)/27==haar
    assert perm==6 and neg==len(tests)-6
    print('D=%d p=%d n=%d. %d tests, %d non-graphs, %d cubic seeds, stabilizer weight %s. PASS'
          %(D,p,n,len(tests),defects,len(states),s))
    if D==25:
        print('D=25 special mixture 16/27 and 11/27 on both cubic families PASS')
    return len(tests),neg

if __name__=='__main__':
    results=[run(p,n) for p,n in [(5,1),(7,1),(3,2),(11,1),(13,1),(5,2),(3,3),(7,2)]]
    print('PASS %d exact commutant tests. Weight perturbation detected by %d tests.'%
          tuple(map(sum,zip(*results))))
