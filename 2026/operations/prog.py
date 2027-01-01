MOD = 1000000007

n = int(input())
a = list(map(int, input().split()))
ans = 1
res = a[0]
for i in range(1, n):
    if (res & a[i]) == 0:
        ans = ans * 2 % MOD
    res += a[i]
print(ans)