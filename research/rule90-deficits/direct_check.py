"""Direct check: does rule 90 from one cell on a ring of width n return after L steps?
State = n-bit int; one step = rotl(1) XOR rotr(1). T^k applied by binary expansion:
T^(2^j) = x^(2^j) + x^(-2^j) over GF(2), so each set bit of k costs one rotl/rotr/xor."""
import sys
def rot(s,a,n,mask): a%=n; return ((s<<a)|(s>>(n-a)))&mask
def apply(s,k,n):
    mask=(1<<n)-1; j=0
    while k:
        if k&1:
            a=pow(2,j,n); s=rot(s,a,n,mask)^rot(s,n-a,n,mask)
        k>>=1; j+=1
    return s
def returns(n,L):
    s1=apply(1,1,n)            # one step in: already on the cycle for odd n
    return apply(s1,L,n)==s1
for n,s in [(229,38),(37,18),(61,30),(101,50),(199,99),(541,270)]:
    q=2**s-1
    print(n, 'q:',returns(n,q), ' q/3:',returns(n,q//3) if q%3==0 else '-', ' q/7:',returns(n,q//7) if q%7==0 else '-')
