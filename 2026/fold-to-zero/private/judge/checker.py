"""本地独立校验器。调用：python checker.py input.in contestant.out [jury.ans]。"""
import sys
from pathlib import Path

from validator import parse_input


class WrongAnswer(ValueError):
    pass


def check_output(cases, raw):
    tokens = iter(raw.split())

    def read(low, high):
        token = next(tokens, None)
        if token is None:
            raise WrongAnswer('输出提前结束')
        digits = token[1:] if token[:1] in (b'+', b'-') else token
        if len(token) > 11 or not digits or not digits.isdigit():
            raise WrongAnswer('输出包含非法整数')
        value = int(token)
        if not low <= value <= high:
            raise WrongAnswer('输出整数超出范围')
        return value

    for tc, original in enumerate(cases, 1):
        k = read(-1, 40)
        mixed = any((v & 1) != (original[0] & 1) for v in original)
        if k == -1:
            if not mixed:
                raise WrongAnswer('第 {} 个测试用例存在方案，不能输出 -1'.format(tc))
            continue
        a = original[:]
        for _ in range(k):
            x = read(0, 10**9)
            a = [abs(v - x) for v in a]
        if any(a):
            raise WrongAnswer('第 {} 个测试用例操作后仍有非零元素'.format(tc))
    if next(tokens, None) is not None:
        raise WrongAnswer('输出末尾存在多余内容')


if __name__ == '__main__':
    if len(sys.argv) not in (3, 4):
        print('用法：python checker.py input.in contestant.out [jury.ans]', file=sys.stderr)
        sys.exit(2)
    try:
        cases = parse_input(Path(sys.argv[1]).read_bytes())
        raw = Path(sys.argv[2]).read_bytes()
    except (OSError, ValueError) as exc:
        print('FAIL: ' + str(exc), file=sys.stderr)
        sys.exit(2)
    try:
        check_output(cases, raw)
    except WrongAnswer as exc:
        print('WA: ' + str(exc))
        sys.exit(1)
    print('AC')
