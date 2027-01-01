from random import seed, randrange

def gen(lima, limb):
    return randrange(1, lima + 1), randrange(1, limb + 1)

lim_n = [1, 2, 3, 5, 40, 2, 2, 9, 40, 40, 8, 20] + [40]*8
lim_m = [1, 4, 6, 8, 2, 500, 2, 500, 9, 500, 80, 100] + [500]*8
fixed_n = [40, 1, 40, 39, 40]
fixed_m = [500, 500, 1, 500, 499]

seed()
for tid in range(20):
    with open('test%d.in'%tid, 'w') as f:
        a, b = gen(lim_n[tid], lim_m[tid])
        f.write(f'{a} {b}')
for tid in range(20, 25):
    with open('test%d.in'%tid, 'w') as f:
        f.write(f'{fixed_n[tid-20]} {fixed_m[tid-20]}')