def solution(fin, fout):
    c = int(fin.readline())
    div_c = []
    i = 1
    while i * i <= c:
        if c % i == 0:
            div_c.append(i)
            div_c.append(c // i)
        i += 1
    div = sorted(set(d1 * d2 for d1 in div_c for d2 in div_c))
    fout.write(f'{len(div)}\n')
    for d in div:
        fout.write(f'{d + c} {c*c//d + c}\n')

for tid in range(25):
    with open('harmonic/test%d.in'%tid, 'r') as fin:
        with open('harmonic/test%d.out'%tid, 'w') as fout:
            solution(fin, fout)