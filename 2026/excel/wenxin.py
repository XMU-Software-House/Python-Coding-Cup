s = input().strip()
a = []
r = 0
for c in s:
    v = ord(c) - 64
    x = r * 26 + v
    q = x // 26
    r = x % 26
    if q > 0 or a:
        a.append(q)
if r > 0:
    i = len(a) - 1
    while i >= 0:
        a[i] += 1
        if a[i] < 26:
            break
        a[i] = 0
        i -= 1
    if i < 0:
        a.insert(0, 1)
if not a:
    a.append(0)
res = ''.join(chr(x + 64) for x in a)
print(res)
