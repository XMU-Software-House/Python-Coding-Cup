import math
from collections import Counter

n, m = map(int, input().split())
cnt = Counter()
for b in range(1, n + 1):
    for c in range(1, n + 1):
        for d in range(1, n + 1):
            for e in range(1, n + 1):
                num = b * e
                denom = c * e + d
                gcd = math.gcd(num, denom)
                cnt[(num // gcd, denom // gcd)] += 1
ans = 0
for a in range(1, n + 1):
    for f in range(1, m + 1):
        for g in range(1, m + 1):
            num = g - a * f
            if num > 0:
                gcd = math.gcd(num, f)
                ans += cnt[(num // gcd, f // gcd)]
print(ans)