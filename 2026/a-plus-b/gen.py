from random import seed, choice, randrange
from functools import reduce

def gen(n):
    s = choice(['', '-'])
    s += chr(randrange(49, 58))
    if n > 1:
        s += reduce(str.__add__, map(chr, (randrange(48, 58) for _ in range(n - 1))))
    return s

len1 = [1, 2, 1, 5, 10, 10, 20, 40, 2026, 1103, 2026, 5, 4000, 4000, 3999, 2, 4000, 1, 4000, 2026]
len2 = [1, 1, 2, 10, 5, 10, 20, 40, 1103, 2026, 5, 2026, 4000, 3999, 4000, 4000, 2, 4000, 4000, 4000]

seed()
for tid in range(20):
    with open('test%d.in'%tid, 'w') as f:
        f.write(gen(len1[tid]))
        f.write(' ')
        f.write(gen(len2[tid]))