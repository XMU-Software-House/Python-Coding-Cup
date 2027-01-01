import math

GCD = [[math.gcd(x, y) for y in range(1641)] for x in range(1641)]

n, m = map(int, input().split())
cnt = [[0 for y in range(1641)] for x in range(1601)]
for b in range(1, n + 1):
    for c in range(1, n + 1):
        for d in range(1, n + 1):
            for e in range(1, n + 1):
                num = b * e
                denom = c * e + d
                cnt[num//GCD[num][denom]][denom//GCD[num][denom]] += 1
ans = 0
for a in range(1, n + 1):
    for f in range(1, m + 1):
        for g in range(1, m + 1):
            num = g - a*f
            if num > 0:
                ans += cnt[num//GCD[num][f]][f//GCD[num][f]] # indices in range
print(ans)