def solution(fin, fout):
    fout.write(str(sum(map(int, fin.readline().split()))))
    fout.write('\n')

for tid in range(23, 24):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)