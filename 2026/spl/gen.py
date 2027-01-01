from random import seed, gauss

def gen(mu):
    x = 0.
    while x < 1e-2 or x > 1e7:
        x = gauss(mu, mu)
    return x

seed()
mu = [1e0, 1e1, 4e2, 1e3, 5e4, 9e5, 3e6]
for tid in range(7):
    with open('test%d.in'%tid, 'w') as f:
        f.write('%.2f'%(gen(mu[tid])))
        f.write(' 0')
for tid in range(7, 14):
    with open('test%d.in'%tid, 'w') as f:
        f.write('%.2f'%(gen(mu[tid - 7])))
        f.write(' 1')