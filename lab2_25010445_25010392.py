"""
CS214 Discrete Structures - Lab 2: Number Theory

Rename this file to lab2_<ID1>_<ID2>.py before submitting.
Keep the function names unchanged: your code is tested automatically.
"""


# 1. Prime Number Checker
def sieve(limit: int) -> list[int]:
    if limit < 2:
        return []
    primes_flag = [True] * (limit + 1)
    primes_flag[0] = primes_flag[1] = False
    p = 2
    while p * p <= limit:
        if primes_flag[p]:
            for multiple in range(p * p, limit + 1, p):
                primes_flag[multiple] = False
        p += 1

    primes = []
    for i in range(2, limit + 1):
        if primes_flag[i]:
            primes.append(i)
    return primes


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    primes = sieve(n)
    if n in primes:
        return True
    return False


# 2. Prime Factorization
# e.g. prime_factors(360) == [2, 2, 2, 3, 3, 5]
def prime_factors(n: int) -> list[int]:
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


# 3. GCD and LCM Computation
# a)
def gcd_euclid(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def lcm_euclid(a: int, b: int) -> int:
    return (a * b) // gcd_euclid(a, b)


# b)
def gcd_factorization(a: int, b: int) -> int:
    counts_a = {}
    for p in prime_factors(a):
        counts_a[p] = counts_a.get(p, 0) + 1

    counts_b = {}
    for p in prime_factors(b):
        counts_b[p] = counts_b.get(p, 0) + 1

    result = 1
    for p in counts_a:
        if p in counts_b:
            result *= p ** min(counts_a[p], counts_b[p])
    return result


def lcm_factorization(a: int, b: int) -> int:
    counts_a = {}
    for p in prime_factors(a):
        counts_a[p] = counts_a.get(p, 0) + 1

    counts_b = {}
    for p in prime_factors(b):
        counts_b[p] = counts_b.get(p, 0) + 1

    result = 1
    for p in counts_a:
        if p in counts_b:
            result *= p ** max(counts_a[p], counts_b[p])
        else:
            result *= p ** counts_a[p]

    for p in counts_b:
        if p not in counts_a:
            result *= p ** counts_b[p]

    return result


def main():
    # 1. Prime Number Checker
    limit = int(input("Enter upper limit for Sieve: "))
    print("Primes up to", limit, ":", sieve(limit))

    n = int(input("Enter a positive integer to check if prime: "))
    print(f"Is {n} prime?:", is_prime(n))

    # 2. Prime Factorization
    num = int(input("Enter a positive integer to factorize: "))
    print(f"Prime factors of {num}:", prime_factors(num))

    # 3. GCD and LCM Computation
    a = int(input("Enter first positive integer (a): "))
    b = int(input("Enter second positive integer (b): "))
    print("GCD (Euclid):", gcd_euclid(a, b))
    print("LCM (Euclid):", lcm_euclid(a, b))
    print("GCD (Factorization):", gcd_factorization(a, b))
    print("LCM (Factorization):", lcm_factorization(a, b))


if __name__ == "__main__":
    main()