a, b, h = map(int, input().split())
c, d = a + h - 1, b + h - 1
print(((2*a + c) * b + (2*c + a) * d + h - 1) * h // 6)