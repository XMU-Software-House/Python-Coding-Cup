from random import seed, randrange

def gen(lima, limb, limh):
    return randrange(1, lima + 1), randrange(1, limb + 1), randrange(1, limh + 1)

lima = [1, 4, 6, 8, 1000000000, 2, 2, 10, 1000000000, 1000000000, 1000, 100000, 10000000] + [1000000000]*7
limb = [1, 4, 6, 8, 2, 1000000000, 2, 1000000000, 10, 1000000000, 1000, 100000, 10000000] + [1000000000]*7
limh = [1, 8, 4, 12, 2, 2, 1000000000, 1000000000, 1000000000, 10, 1000, 100000, 10000000] + [1000000000]*7

seed()
for tid in range(20):
    with open('test%d.in'%tid, 'w') as f:
        a, b, h = gen(lima[tid], limb[tid], limh[tid])
        f.write(f'{a} {b} {h}')