"""生成自有数据。固定种子，不包含原题隐藏测试。"""
import argparse
import hashlib
import itertools
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'private' / 'judge'))
sys.path.insert(0, str(ROOT / 'private' / 'solutions'))
from validator import parse_input
from std import construct


def encode(cases):
    lines = [str(len(cases))]
    for a in cases:
        lines.extend((str(len(a)), ' '.join(map(str, a))))
    return ('\n'.join(lines) + '\n').encode('ascii')


def answer(cases):
    lines = []
    for a in cases:
        ops = construct(a)
        if ops is None:
            lines.append('-1')
        else:
            lines.extend((str(len(ops)), ' '.join(map(str, ops))))
    return ('\n'.join(lines) + '\n').encode('ascii')


def make_suite():
    rng = random.Random(19910020261114)
    m = 200000
    cases = parse_input((ROOT / 'public' / 'sample.in').read_bytes())
    yield '01-sample', '题面样例；全零、单点、可行与无解', cases
    tiny = [[v] for v in (0, 1, 2, 3, 10**9 - 1, 10**9)]
    tiny += [[v] * n for v in (0, 1, 2, 999999999, 10**9) for n in (2, 3, 4)]
    tiny += [[0, 2], [1, 3], [0, 1], [0, 1, 0], [1, 0, 1],
             [1, 3, 5], [0, 2, 4], [0, 2, 0], [2, 0, 4],
             [0, 2, 10**9], [999999997, 999999999], [0, 10**9],
             [0, 999999999], [1, 10**9], [1, 999999999]]
    tiny += [[0] + [1 << j for j in range(1, 30)],
             [0, 10**9] + [1 << j for j in range(1, 30)],
             [0] * 100 + [10**9]]
    yield '02-boundaries', '奇偶性、常数、端点、全奇数和长构造的定向边界', tiny
    small = [list(a) for n in range(1, 5) for a in itertools.combinations(range(13), n)]
    yield '03-exhaustive', '0 到 12 内、至多四种不同坐标的全部组合', small
    yield '04-all-zero', '最大 n，全零', [[0] * m]
    yield '05-equal-odd', '最大 n，全部等于最大奇数', [[999999999] * m]
    yield '06-equal-even', '最大 n，全部等于上界', [[10**9] * m]
    yield '07-random-even', '最大 n，全范围随机偶数', [[rng.randrange(500000001) * 2 for _ in range(m)]]
    yield '08-random-odd', '最大 n，全范围随机奇数', [[rng.randrange(500000000) * 2 + 1 for _ in range(m)]]
    a = [rng.randrange(500000001) * 2 for _ in range(m)]
    a[-1] = 999999999
    yield '09-last-odd', '最大 n，只有最后一个元素异奇偶', [a]
    a = [rng.randrange(500000001) * 2 for _ in range(m)]
    a[m // 2] = 1
    yield '10-middle-odd', '最大 n，首尾同奇偶但中间藏一个奇数', [a]
    many = []
    for i in range(10000):
        p = i % 2
        a = [rng.randrange(500000000) * 2 + p for _ in range(20)]
        if i % 4 == 0:
            a[10] ^= 1
        if i % 13 == 0:
            a = [0] * 20
        many.append(a)
    yield '11-max-t-full-n', '最大 t 且总 n 达到上限，穿插全零与无解', many
    yield '12-few-values', '最大 n，大量重复和少数分离坐标', [[rng.choice((0, 2, 500000000, 10**9)) for _ in range(m)]]
    powers = [0, 10**9] + [1 << j for j in range(1, 30)]
    yield '13-powers', '最大 n，多种二进制尺度，防过早终止', [[powers[i % len(powers)] for i in range(m)]]
    yield '14-near-max-even', '最大 n，靠近上界且间隔很小的偶数', [[10**9 - rng.randrange(1000) * 2 for _ in range(m)]]
    yield '15-near-max-odd', '最大 n，靠近上界且间隔很小的奇数', [[999999999 - rng.randrange(1000) * 2 for _ in range(m)]]
    yield '16-sorted-even', '最大 n，密集严格递增偶数', [[i * 2 for i in range(m)]]
    yield '17-sorted-odd', '最大 n，密集严格递增奇数', [[i * 2 + 1 for i in range(m)]]
    yield '18-reversed-even', '最大 n，严格递减并跨越大范围', [[10**9 - i * 4998 for i in range(m)]]
    yield '19-alternating', '最大 n，奇偶交替', [[0 if i % 2 == 0 else 999999999 for i in range(m)]]
    boundary = []
    for j in range(1, 30):
        v = 1 << j
        boundary += [[0, 2, v - 2, v], [1, 3, v - 1, v + 1], [0, v, v - 1]]
    yield '20-power-boundaries', '2 的幂附近的奇偶与取整边界', boundary
    medium = []
    for i in range(1000):
        p = i % 2
        a = [rng.randrange(500000000) * 2 + p for _ in range(200)]
        if i % 5 == 0:
            a[rng.randrange(200)] ^= 1
        medium.append(a)
    yield '21-medium-random', '1000 个中等测试，可行和无解混合', medium
    variable = []
    remaining = m
    while remaining:
        n = rng.randint(1, min(remaining, 5000))
        p = rng.randrange(2)
        a = [rng.randrange(500000000) * 2 + p for _ in range(n)]
        if n > 1 and rng.randrange(4) == 0:
            a[rng.randrange(n)] ^= 1
        variable.append(a)
        remaining -= n
    yield '22-variable-random', '不同长度的随机测试，总 n 达到上限', variable
    tiny_many = []
    for i in range(10000):
        n = i % 3 + 1
        p = i % 2
        a = [rng.randrange(500000000) * 2 + p for _ in range(n)]
        if i % 7 == 0:
            a = [0] * n
        if n > 1 and i % 11 == 0:
            a[-1] ^= 1
        tiny_many.append(a)
    yield '23-max-t-tiny', '最大 t，大量单点和微型测试，检查多测解析', tiny_many
    yield '24-bit-patterns', '最大 n，确定性的低位与高位混合模式', [[((i * 499979) % 1000000001) & ~1 for i in range(m)]]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--force', action='store_true')
    args = parser.parse_args()
    dest = ROOT / 'private' / 'data'
    dest.mkdir(parents=True, exist_ok=True)
    if any(dest.iterdir()) and not args.force:
        raise SystemExit('数据目录非空；如需重建，请使用 --force')
    manifest = []
    for name, purpose, cases in make_suite():
        raw = encode(cases)
        parse_input(raw)
        out = answer(cases)
        (dest / (name + '.in')).write_bytes(raw)
        (dest / (name + '.ans')).write_bytes(out)
        row = {
            'name': name, 'purpose': purpose, 't': len(cases),
            'sum_n': sum(map(len, cases)), 'max_n': max(map(len, cases)),
            'solvable': sum(len({x & 1 for x in a}) == 1 for a in cases),
            'input_sha256': hashlib.sha256(raw).hexdigest(),
            'answer_sha256': hashlib.sha256(out).hexdigest(),
        }
        manifest.append(row)
        print('{}: t={}, sum_n={}'.format(name, row['t'], row['sum_n']), flush=True)
    (dest / 'manifest.json').write_text(json.dumps({
        'seed': 19910020261114, 'files': manifest,
    }, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
