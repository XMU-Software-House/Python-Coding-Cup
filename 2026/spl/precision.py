from math import log10

max_diff = 0
for i in range(1, 1000000001):
    p = i * .01
    ans = log10(p / .02) * 20
    max_diff = max(max_diff, abs(ans - round(ans)))
print(max_diff)
max_diff = 0
for i in range(1, 1000000001):
    p = i * .01
    ans = log10(p / .001) * 20
    max_diff = max(max_diff, abs(ans - round(ans)))
print(max_diff)

# 0.49999999934323114
# 0.49999999934323114