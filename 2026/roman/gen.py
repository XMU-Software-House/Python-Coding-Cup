from random import seed, choice, randrange

def int_to_roman(x):
    if x < 1 or x > 3999:
        return None
    thousands = ['', 'M', 'MM', 'MMM']
    hundreds = ['', 'C', 'CC', 'CCC', 'CD', 'D', 'DC', 'DCC', 'DCCC', 'CM']
    tens = ['', 'X', 'XX', 'XXX', 'XL', 'L', 'LX', 'LXX', 'LXXX', 'XC']
    ones = ['', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX']
    ret = thousands[x // 1000]
    x %= 1000
    ret += hundreds[x // 100]
    x %= 100
    ret += tens[x // 10]
    x %= 10
    ret += ones[x]
    return ret

def gen(T):
    numerals = ['I','V','X','L','C','D','M']
    for _ in range(T):
        x = randrange(1, 4000)
        str = int_to_roman(x)
        yield str
        x2 = x - x % 1000 // 100 * 100
        if x2 >= 1 and x2 <= 3999:
            yield int_to_roman(x2)
        elif x >= 10:
            yield int_to_roman(x - x % 10)
        else:
            yield int_to_roman(3999 if x % 2 == 1 else 1)
        pos = randrange(len(str))
        yield str[:pos] + choice(numerals) + str[pos+1:]

def gen2():
    yield 'IIII'
    yield 'M'
    yield 'IC'
    yield 'DIX'
    yield 'LIX'
    yield 'IL'
    yield 'MMMM'
    yield 'LXXXX'
    for _ in range(192):
        x = randrange(1, 4000)
        str = int_to_roman(x)
        pos = randrange(len(str))
        yield str[:pos] + chr(randrange(65, 65 + 26)) + str[pos+1:]

seed()
for tid in range(5):
    with open('test%d.in'%tid, 'w') as f:
        f.write('20000\n')
        for str in gen(6600):
            f.write(str)
            f.write('\n')
        for str in gen2():
            f.write(str)
            f.write('\n')