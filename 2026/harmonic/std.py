c = int(input())
div_c = []
i = 1
while i * i <= c:
    if c % i == 0:
        div_c.append(i)
        div_c.append(c // i)
    i += 1
div = sorted(set(d1 * d2 for d1 in div_c for d2 in div_c))
print(len(div))
for d in div:
    print(d + c, c*c//d + c)