LEN = 200001

class BigInt:
    def __init__(self, s=''):
        self.sign = 1 if s.startswith('-') else 0
        l = len(s) - self.sign
        self.a = [ord(s[i]) - 48 for i in range(len(s) - 1, self.sign - 1, -1)]
        self.a += [0 for _ in range(LEN - l)]

    def __str__(self):
        s = '' if self.sign == 0 else '-'
        started = False
        for i in range(LEN - 1, -1, -1):
            if self.a[i] > 0:
                started = True
            if started:
                s += chr(self.a[i] + 48)
        if not started:
            s += '0'
        return s
    
    def __add__(self, other):
        res = BigInt()
        if self.sign == other.sign:
            res.sign = self.sign
            for i in range(LEN):
                res.a[i] += self.a[i] + other.a[i]
                if res.a[i] >= 10:
                    res.a[i + 1] = 1
                    res.a[i] -= 10
        else:
            if self.sign == 1:
                self, other = other, self
            # self.sign = 0, other.sign = 1
            for i in range(LEN - 1, -1, -1):
                if self.a[i] < other.a[i]:
                    res.sign = 1
                    self, other = other, self
                    break
                elif self.a[i] > other.a[i]:
                    break
            # |res.a| = |self.a| - |other.a|
            for i in range(LEN):
                res.a[i] += self.a[i] - other.a[i]
                if res.a[i] < 0:
                    res.a[i + 1] = -1
                    res.a[i] += 10
        return res

def solution(fin, fout):
    a, b = map(BigInt, fin.readline().split())
    fout.write(str(a + b))
    fout.write('\n')

# for tid in range(25):
for tid in range(25, 50):
    with open('test%d.in'%tid, 'r') as fin:
        with open('test%d.out'%tid, 'w') as fout:
            solution(fin, fout)