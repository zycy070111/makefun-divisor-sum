import os
from math import gcd, isqrt, prod

# Sieve of Eratosthenes for the trial-division primes below 1000.
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(range(_i * _i, 1000, _i))
SMALL_PRIMES = [i for i in range(1000) if _sieve[i]]
del _sieve, _i
# One gcd against the primorial reveals every small prime factor at once,
# instead of trial-dividing by all 168 primes for each leftover.
PRIMORIAL = prod(SMALL_PRIMES)

# Bases that make Miller-Rabin deterministic for every n < 2**64.
MR_BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    """Deterministic primality test for n < 2**64 (n is odd, no small factor)."""
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in MR_BASES:
        if a >= n:
            a %= n
            if a == 0:
                continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard_brent(n):
    """Return a nontrivial factor of composite n; retry with a new constant
    whenever a cycle closes without splitting n."""
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r <<= 1
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g < n:
            return g
        c += 1


def sigma(n):
    """Sum of all positive divisors of n, from its prime factorization."""
    factors = {}
    stack = [n]
    while stack:
        m = stack.pop()
        g = gcd(m, PRIMORIAL)
        if g > 1:
            for p in SMALL_PRIMES:
                if g == 1:
                    break
                if g % p == 0:
                    e = 0
                    while m % p == 0:
                        m //= p
                        e += 1
                    factors[p] = factors.get(p, 0) + e
                    g //= p
            if m == 1:
                continue
        r = isqrt(m)
        if r * r == m:
            # A square (e.g. a large prime squared) splits at once; rho
            # would need about sqrt(r) steps to find the same split.
            stack.append(r)
            stack.append(r)
        elif is_prime(m):
            factors[m] = factors.get(m, 0) + 1
        else:
            d = pollard_brent(m)
            stack.append(d)
            stack.append(m // d)
    return prod(
        p + 1 if e == 1 else (p ** (e + 1) - 1) // (p - 1)
        for p, e in factors.items()
    )


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    answers = []
    cache = {}
    for x in nums[1 : 1 + nums[0]]:
        ans = cache.get(x)
        if ans is None:
            ans = cache[x] = sigma(x)
        answers.append(str(ans))
    return "\n".join(answers) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            result = solve(fh.read())
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(result)
    else:
        import sys

        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
