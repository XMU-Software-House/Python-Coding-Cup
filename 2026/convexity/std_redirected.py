def solution(fin, fout):
    points = [(0, 0) for _ in range(6)]
    for i in range(1, 5):
        points[i] = tuple(map(int, fin.readline().split()))
    points[0], points[5] = points[4], points[1]
    def vec(p, q):
        return q[0] - p[0], q[1] - p[1]
    def cross(a, b):
        return a[0]*b[1] - a[1]*b[0]
    pos = cross(vec(points[0], points[1]), vec(points[1], points[2])) > 0
    ok = (
        (cross(vec(points[i-1], points[i]), vec(points[i], points[i+1])) > 0) == pos
        for i in range(2, 5)
    )
    fout.write('Yes' if all(ok) else 'No')

for tid in range(15):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)