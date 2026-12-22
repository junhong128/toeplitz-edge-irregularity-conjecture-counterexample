from itertools import product
def sums(a):return [x+y for i,x in enumerate(a) for y in a[i+1:i+4]]
assert all(len(set(sums(a)))<9 for a in product(range(1,7),repeat=5))
assert sorted(sums([1,3,4,5,7]))==list(range(4,13))
a=[2,1,5,3,9,6,10,11,12]
while len(a)<410:
    k=(3*len(a)-3)//2
    assert len(set(a))==len(a) and max(a)==k and min(a)==1
    assert sorted(sums(a))==list(range(3,2*k))
    if len(a)==9:print(sums(a))
    a.extend(k+j for j in (2,4,5,6))
print('Passed n=5 and all n=1 mod 4 through 409')
