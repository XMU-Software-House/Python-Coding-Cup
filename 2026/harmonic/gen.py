from random import seed, randrange

def gen(lim):
    return randrange(1, lim + 1)

lim = [1, 1000, 1000000, 1000000000, 1000000000, 1000000000]
primes = [11, 113, 2081, 25411, 413069, 8559227, 131415941, 863156323]
squares = [144, 1545049, 4334724, 645718921, 100000000]
special = [2, 16, 536870912, 1000000000, 98017920, 931170240]

seed()
c = [gen(lim[i]) for i in range(6)] + primes + squares + special
for tid in range(25):
    with open('harmonic/test%d.in'%tid, 'w') as f:
        f.write(f'{c[tid]}')