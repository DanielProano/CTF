
def GCD_find(a, b):
    if b == 0:
        return a
    return GCD_find(b, a % b)


def extended(u, v, y, x):
    a = u * y + x * v
    if a == 1:
        print(u, v)

def find_mod(x, y, mod):
    if y % mod == x:
        print(y)

# a^2 = x mod p (x is a list of possible quadratics in this
def find_modular_arithmetic(possible, p):
    for i in range(p):
        double = i * i
        left_over = double % p
        for j in possible:
            if j == left_over:
                print(f"Success: {i}")


# (a / p) = a ^ (p - 1) / 2 mod p
def legendre_sym(x, p):
    for i in x:
        num = pow(i, ((p - 1) // 2), p)
        if num == 1:
            print(i)

# p = 3 mod 4
def special_legendre(x, z):
    a = pow(x, (z + 1) // 4, z)
    print(a)


class tonelli_shanks:
    def eulers_criterion(self, pot, p):
        if pow(pot, ((p - 1) // 2), p) == 1:
            return True
        return False
    def find_S_Q(self, p):
        S = 0
        Q = p - 1
        while Q % 2 == 0:
            Q //= 2
            S += 1
        return S, Q
    def find_z(self, p):
        for i in range(2, p, 1):
            z = self.eulers_criterion(i, p)
            if not z:
                return i

    def loop(self, M, c, t, R, p):
        if t == 1:
            return R
        for z in range(1, M):
            if t ** (2 ** z) % p == 1:
                i = z
                break
        b = pow(c, 2 ** (M - i - 1), p)
        return self.loop(i, pow(b, 2, p), (t * pow(b, 2, p)) % p, pow(R * b, 1, p), p)

# We can find x = a mod N without x if we know n1, n2, and n3 multiply to give N & their remainders
def chinese_remainder(N, a, z, b, y, c, x):
    for i in reversed(range(N)):
        if i % a == z and i % b == y and i % c == x:
            return i

print(chinese_remainder(935, 5, 2, 11, 3, 17, 5))