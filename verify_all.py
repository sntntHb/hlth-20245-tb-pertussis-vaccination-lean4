import random
from fractions import Fraction
rng = random.Random(20245)
for _ in range(5000):
    I = Fraction(rng.randint(50, 1000), 1); e = Fraction(rng.randint(50, 99), 100)
    c0 = Fraction(rng.randint(10, 60), 100); c1 = c0 + Fraction(rng.randint(1, 39), 100)
    assert I * (1 - e * c0) - I * (1 - e * c1) == I * e * (c1 - c0) > 0
    r0 = Fraction(rng.randint(1, 49), 100); r1 = Fraction(rng.randint(1, 49), 100)
    assert r0 * r1 < r0 and r0 * r1 < r1
assert Fraction(1, 4) * Fraction(1, 5) == Fraction(1, 20) < Fraction(1, 5)
print("HLTH-20245 VERIFY_ALL_PASS (5000 trials)")
