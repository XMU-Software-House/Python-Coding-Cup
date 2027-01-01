a, b = map(int, input().split())
le, ri = 0, b
for _ in range(100):
    mid = (le + ri) / 2
    if 2*mid*mid*mid + a*mid*mid - a*b*b < 0:
        le = mid
    else:
        ri = mid
print(ri * 2)