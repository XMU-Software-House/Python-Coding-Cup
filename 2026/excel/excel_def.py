def excel_num(n):
    if n == 1:
        return 'A'
    str = excel_num(n - 1)
    pos = len(str) - 1
    while pos >= 0 and str[pos] == 'Z':
        pos -= 1
    if pos == -1:
        return 'A' * (len(str) + 1)
    return str[:pos] + chr(ord(str[pos]) + 1) + 'A' * (len(str) - pos - 1)