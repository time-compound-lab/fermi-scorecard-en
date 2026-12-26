"""Score a question of your own. Change the three places below, then run: python3 mine.py"""
import math

# 1) Assumptions: (name, your number, low, high, actual value, 1 to multiply / -1 to divide)
ROWS = [
    ("U.S. population", 340_000_000, 335_000_000, 345_000_000, 341_784_857, 1),
    ("Movies per person per year", 3, 2, 5, 2.13, 1),
    ("Price of a ticket", 11, 9, 13, 11.96, 1),
]
# 2) Any fixed number the assumptions are multiplied by (365 days, for example; otherwise 1)
CONST = 1
# 3) The actual total
TOTAL = 8_870_000_000

mine = middle = CONST
product, total_miss, width2 = 1, 1, 0
for name, v, lo, hi, real, sign in ROWS:
    push = (v / real) ** sign
    print(f"{name}: push {push + 1e-9:.2f}, {'in' if lo <= real <= hi else 'out of'} range")
    mine *= v ** sign
    middle *= math.sqrt(lo * hi) ** sign
    product *= push
    total_miss *= max(push, 1 / push)
    width2 += math.log(math.sqrt(hi / lo)) ** 2
ratio, w = mine / TOTAL, math.exp(math.sqrt(width2))
gap = ratio / product
total_miss *= max(gap, 1 / gap)
print(f"Formula gap {gap:.2f}")
print(f"Total {mine:,.0f}, which is {ratio:.2f}x the actual figure. Digit error {abs(math.log10(ratio)):.2f}")
print(f"Total miss {total_miss:.2f}x, leftover miss {max(ratio, 1/ratio):.2f}x")
print(f"Range for the total {middle/w:,.0f} to {middle*w:,.0f}: actual figure {'in' if middle/w <= TOTAL <= middle*w else 'out of'} range")
