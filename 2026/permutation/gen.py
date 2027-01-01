from random import seed, randrange
from math import factorial

def gen(n):
    assert n >= 2
    c_lim = factorial(n) // 2
    p, q, c = 0, 0, randrange(1, c_lim + 1)
    while p == q:
        p, q = randrange(1, n + 1), randrange(1, n + 1)
    return n, p, q, c

lim = [2, 3, 4, 11, 12, 48, 95, 192, 397, 1018, 1499] + [1555]*8

print(len(lim))
seed()
for tid in range(19):
    with open('test%d.in'%tid, 'w') as f:
        n, p, q, c = gen(lim[tid])
        f.write(f'{n} {p} {q} {c}')
with open('test19.in', 'w') as f:
    n, p, q, c = 1555, 1255, 1254, factorial(1555)//2 - randrange(factorial(8))
    f.write(f'{n} {p} {q} {c}')
with open('test20.in', 'w') as f:
    n, p, q, c = 1555, 1, 2, 1
    f.write(f'{n} {p} {q} {c}')
with open('test21.in', 'w') as f:
    n, p, q, c = 1555, 1, 2, factorial(1555)//2
    f.write(f'{n} {p} {q} {c}')
with open('test22.in', 'w') as f:
    n, p, q, c = 1555, 2, 1, 1
    f.write(f'{n} {p} {q} {c}')
with open('test23.in', 'w') as f:
    n, p, q, c = 1555, 778, 777, factorial(1555)//2
    f.write(f'{n} {p} {q} {c}')
with open('test24.in', 'w') as f:
    n, p, q, c = 1555, 777, 778, factorial(1555)//2
    f.write(f'{n} {p} {q} {c}')