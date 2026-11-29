"""Why does N = 37 fall short of the 2^s - 1 bound by a factor of 3?

In GF(2)[x]/(Phi_37), a field with 2^36 elements (Phi_37 is irreducible because 2 has order 36 mod 37),
x is a primitive 37th root of unity, alpha. One step of rule 90 multiplies by T = alpha + 1/alpha =
alpha^-1 * (1 + alpha)^2. alpha is a cube (gcd(3, 37) = 1), so T is a cube iff (1 + alpha) is one.
This checks both facts numerically and confirms the cycle length found by brute force.
"""
P = sum(1 << i for i in range(37))           # Phi_37 = 1 + x + ... + x^36 over GF(2)

def mulmod(a, b, m=P):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> 36 & 1: a ^= m
    return r

def powmod(a, e):
    r = 1
    while e:
        if e & 1: r = mulmod(r, a)
        a = mulmod(a, a); e >>= 1
    return r

order = 2**36 - 1
x = 0b10
inv_x = powmod(x, 36)                          # x^37 = 1, so x^-1 = x^36
T = mulmod(x, 1) ^ inv_x
print("T is a cube in GF(2^36):       ", powmod(T, order // 3) == 1)
print("1 + alpha is a cube in GF(2^36):", powmod(x ^ 1, order // 3) == 1)
print("T^87381 == 1:", powmod(T, 87381) == 1, "  T^(87381/p) != 1 for p in 3, 7, 19, 73:",
      all(powmod(T, 87381 // p) != 1 for p in (3, 7, 19, 73) if 87381 % p == 0))
