from math import log10

def solution(fin, fout):
    buf = fin.readline().split()
    p, t = float(buf[0]), buf[1]
    fout.write(str(round(log10(p / (.02 if t == '1' else .001)) * 20)))
    fout.write('\n')

for tid in range(0, 25):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)