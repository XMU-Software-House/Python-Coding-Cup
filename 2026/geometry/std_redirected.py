def solution(fin, fout):
    a, b = map(int, fin.readline().split())
    le, ri = 0, b
    for _ in range(100):
        mid = (le + ri) / 2
        if 2*mid*mid*mid + a*mid*mid - a*b*b < 0:
            le = mid
        else:
            ri = mid
    fout.write(str(ri * 2))
    fout.write('\n')

for tid in range(20):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)