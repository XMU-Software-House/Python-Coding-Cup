import sys
from pathlib import Path


def parse_input(raw):
    tokens = raw.split()
    pos = 0

    def read(low, high):
        nonlocal pos
        if pos == len(tokens):
            raise ValueError('输入缺少整数')
        token = tokens[pos]
        pos += 1
        if len(token) > 11 or not token.isdigit():
            raise ValueError('输入包含非法整数')
        value = int(token)
        if not low <= value <= high:
            raise ValueError('输入整数超出范围')
        return value

    t = read(1, 10000)
    cases = []
    total = 0
    for _ in range(t):
        n = read(1, 200000)
        total += n
        if total > 200000:
            raise ValueError('各测试用例的 n 之和超过 200000')
        cases.append([read(0, 10**9) for _ in range(n)])
    if pos != len(tokens):
        raise ValueError('输入末尾存在多余内容')
    return cases


if __name__ == '__main__':
    try:
        raw = Path(sys.argv[1]).read_bytes() if len(sys.argv) > 1 else sys.stdin.buffer.read()
        cases = parse_input(raw)
        print('OK: {} 个测试用例，{} 个元素'.format(len(cases), sum(map(len, cases))))
    except (ValueError, OSError) as exc:
        print('INVALID: ' + str(exc), file=sys.stderr)
        sys.exit(1)
