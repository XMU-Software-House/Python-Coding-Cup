from random import seed, choice, randrange
from functools import reduce

def gen(n):
    if n == 1:
        return chr(randrange(65, 65 + 26))
    n -= 1
    x = randrange(min(n, 4))
    return reduce(str.__add__, map(chr, (randrange(65, 65 + 26) for _ in range(n - x)))) + 'Z'*x + chr(randrange(65, 65 + 26))

len1 = [2, 10, 20, 40, 200, 800, 20000, 40000, 180000, 248888, 500000, 500000, 500000, 500000]

seed()
print(len(len1))
for tid in range(14):
    with open(f'test{tid}.in', 'w') as f:
        f.write(gen(len1[tid]))

with open('test14.in', 'w') as f:
    f.write('A')
with open('test15.in', 'w') as f:
    f.write('A' + 'Z'*499999)
with open('test16.in', 'w') as f:
    f.write('Z')
with open('test17.in', 'w') as f:
    f.write('Z'*499999 + 'A')
with open('test18.in', 'w') as f:
    f.write('Y' + 'Z'*499999)
with open('test19.in', 'w') as f:
    f.write('A'*500000)