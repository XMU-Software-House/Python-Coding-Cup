def solution():
    input()
    a = list(map(int, input().split()))
    ans = []
    for _ in range(31):
        x = (min(a) + max(a)) >> 1
        a = [abs(y - x) for y in a]
        ans.append(x)
    if any(a):
        print('-1')
    else:
        print(31)
        print(*ans)

T = int(input())
for _ in range(T):
    solution()