from random import seed, randrange

def gen(lima, limb):
    return randrange(1, lima + 1), randrange(1, limb + 1)

lima = [1, 4, 6, 8, 10000000, 2, 2, 10, 10000000, 10000000, 1000, 100000] + [10000000]*8
limb = [1, 4, 6, 8, 2, 10000000, 2, 10000000, 10, 10000000, 1000, 100000] + [10000000]*8

seed()
for tid in range(20):
    with open('test%d.in'%tid, 'w') as f:
        a, b = gen(lima[tid], limb[tid])
        f.write(f'{a} {b}')