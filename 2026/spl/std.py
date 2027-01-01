from math import log10

buf = input().split()
p, t = float(buf[0]), buf[1]
print(round(log10(p / (.02 if t == '1' else .001)) * 20))