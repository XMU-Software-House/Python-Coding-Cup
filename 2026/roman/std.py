def roman_to_int(s):
    numerals = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    ret = 0
    prev = 0
    for c in reversed(s):
        if c not in numerals:
            return 0
        cur = numerals[c]
        if cur < prev:
            ret -= cur
        else:
            ret += cur
        prev = cur
    return ret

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

def solution():
    str = input()
    print('Yes' if int_to_roman(roman_to_int(str)) == str else 'No')

T = int(input())
for _ in range(T):
    solution()