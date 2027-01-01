from random import seed, choice, randrange
from functools import reduce

def gen(n):
    s = choice(['', '-'])
    s += chr(randrange(49, 58))
    if n > 1:
        s += reduce(str.__add__, map(chr, (randrange(48, 58) for _ in range(n - 1))))
    return s

len1 = [1, 1, 10, 20, 20, 100, 400, 10000, 5000, 20000, 20, 80000, 200000, 199999, 1, 200000, 200000, 200000, 123579]
len2 = [1, 2, 20, 10, 20, 100, 400, 5000, 10000, 20, 20000, 80000, 199999, 200000, 200000, 1, 123579, 200000, 200000]

seed()
for tid in range(19):
    with open(f'test{tid+25}.in', 'w') as f:
        f.write(gen(len1[tid]))
        f.write(' ')
        f.write(gen(len2[tid]))

with open('test28.in', 'w') as f:
    f.write('0 -1')
with open('test44.in', 'w') as f:
    f.write('-1 1' + '0'*200000)
with open('test45.in', 'w') as f:
    f.write('0 0')
with open('test46.in', 'w') as f:
    f.write('-' + '9'*200000 + ' 1' + '0'*200000)
with open('test47.in', 'w') as f:
    f.write('-' + '9'*200000 + ' -1')
with open('test48.in', 'w') as f:
    f.write('-1' + '0'*200000 + ' 1' + '0'*200000)
with open('test49.in', 'w') as f:
    f.write('-1' + '0'*200000 + ' -1' + '0'*200000)

# with open('test3.in', 'w') as f:
#     f.write('0 -1')
# with open('test19.in', 'w') as f:
#     f.write('-1 1' + '0'*200000)
# with open('test20.in', 'w') as f:
#     f.write('0 0')
# with open('test21.in', 'w') as f:
#     f.write('-' + '9'*200000 + ' 1' + '0'*200000)
# with open('test22.in', 'w') as f:
#     f.write('-' + '9'*200000 + ' -1')
# with open('test23.in', 'w') as f:
#     f.write('-1' + '0'*200000 + ' 1' + '0'*200000)
# with open('test24.in', 'w') as f:
#     f.write('-1' + '0'*200000 + ' -1' + '0'*200000)