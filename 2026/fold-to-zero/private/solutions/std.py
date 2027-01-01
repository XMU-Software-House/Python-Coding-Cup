import sys


def construct(a):
    if any((x & 1) != (a[0] & 1) for x in a):
        return None
    ans = []
    while max(a):
        x = (min(a) + max(a)) // 2
        ans.append(x)
        a = [abs(v - x) for v in a]
    return ans


def solve():
    data = iter(map(int, sys.stdin.buffer.read().split()))
    t = next(data)
    out = []
    for _ in range(t):
        n = next(data)
        ans = construct([next(data) for _ in range(n)])
        if ans is None:
            out.append('-1')
        else:
            out.append(str(len(ans)))
            out.append(' '.join(map(str, ans)))
    sys.stdout.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    solve()
