"""Chapter 2: how often a total comes out right by luck. Each assumption is off by a random factor between 1/2 and 2
(the logarithm of the factor is uniform, so "half" and "double" weigh the same)."""
import math, random
OK = 1.25                                    # a hit = within 1.25x (0.8 to 1.25)


def luck(n, N=1_000_000, big=2, seed=1994):
    r, L, T = random.Random(seed), math.log(big), math.log(OK)
    hit = good = 0
    for _ in range(N):
        x = [r.uniform(-L, L) for _ in range(n)]
        if abs(sum(x)) <= T:
            hit += 1
            good += max(map(abs, x)) <= T
    return hit / N, good / N


if __name__ == "__main__":
    for n in range(1, 6):
        h, g = luck(n)
        print(f"{n} assumption{'s' if n > 1 else ''}: total is a hit {h:.3f}, every assumption too {g:.3f}, share of hits {g/h:.3f}")
