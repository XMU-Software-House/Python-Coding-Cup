s = input()
pos = len(s) - 2
while pos >= 0 and s[pos] == 'Z':
    pos -= 1
if pos == -1:
    print('A' * len(s))
else:
    print(s[:pos] + chr(ord(s[pos]) + 1) + 'A' * (len(s) - 2 - pos))