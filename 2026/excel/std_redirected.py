def solution(fin, fout):
    s = fin.readline()
    pos = len(s) - 2
    while pos >= 0 and s[pos] == 'Z':
        pos -= 1
    if pos == -1:
        fout.write('A' * len(s))
    else:
        fout.write(s[:pos] + chr(ord(s[pos]) + 1) + 'A' * (len(s) - 2 - pos))

for tid in range(20):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)