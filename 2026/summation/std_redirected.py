def solution(fin, fout):
    a, b, h = map(int, fin.readline().split())
    fout.write(str(h * (6*a*b + (h - 1) * (3*a + 3*b + 2*h - 1)) // 6))
    fout.write('\n')

for tid in range(20):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)