"""验证数据、两份标程、两套校验器与典型错解；只使用标准库。"""
import argparse
import hashlib
import itertools
import json
import platform
import random
import subprocess
import sys
import time
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'private' / 'judge'))
sys.path.insert(0, str(ROOT / 'private' / 'solutions'))
from validator import parse_input
from checker import WrongAnswer, check_output
from std import construct
from generate import answer, encode


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def run_solution(command, raw):
    start = time.perf_counter()
    proc = subprocess.run(command, input=raw, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, timeout=30)
    elapsed = time.perf_counter() - start
    require(proc.returncode == 0, '标程执行失败：' + proc.stderr.decode(errors='replace'))
    return proc.stdout, elapsed


def native_check(exe, infile, outfile, ansfile, accept):
    proc = subprocess.run([str(exe), str(infile), str(outfile), str(ansfile)],
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=30)
    if accept:
        require(proc.returncode == 0, 'C++ 校验器误拒绝：' + proc.stderr.decode(errors='replace'))
    else:
        require(proc.returncode in (1, 2, 4, 8),
                'C++ 校验器误接受或自身失败：' + proc.stderr.decode(errors='replace'))


def python_accepts(cases, raw):
    try:
        check_output(cases, raw)
        return True
    except WrongAnswer:
        return False


def brute_states():
    states = [a for size in range(1, 5) for a in itertools.combinations(range(13), size)]
    reverse = {a: [] for a in states}
    for a in states:
        for x in range(13):
            b = tuple(sorted({abs(v - x) for v in a}))
            reverse[b].append(a)
    seen = {(0,)}
    q = deque(seen)
    while q:
        for a in reverse[q.popleft()]:
            if a not in seen:
                seen.add(a)
                q.append(a)
    for a in states:
        ops = construct(list(a))
        require((ops is not None) == (a in seen), '小值状态图与标程不一致')
        if ops is not None:
            require(len(ops) <= 31, 'Python 构造超过已证明上界')
            for v in a:
                for x in ops:
                    v = abs(v - x)
                require(v == 0, '逐点独立模拟失败')
    return len(states), len(seen)


def regressions(checker_exe, scratch):
    zero40 = b'40\n' + b'0 ' * 40 + b'\n'
    tests = [
        ('全零不操作', [[0, 0]], b'0\n', True),
        ('全零空行', [[0]], b'0\n\n', True),
        ('全零允许 40 次', [[0]], zero40, True),
        ('允许把零移走再折回', [[0]], b'2\n1000000000 1000000000\n', True),
        ('折叠位置上界', [[10**9]], b'1\n1000000000\n', True),
        ('另一种合法构造', [[2, 6, 10]], b'3\n4 4 2\n', True),
        ('无解声明', [[0, 1]], b'-1\n', True),
        ('多测省略空行', [[0], [2], [0, 1]], b'0\n1\n2\n-1\n', True),
        ('空白不敏感', [[2]], b' \r\n1\t2 \r\n', True),
        ('全奇数误判无解', [[1, 3, 5]], b'-1\n', False),
        ('全偶数误判无解', [[0, 2]], b'-1\n', False),
        ('混合奇偶伪造方案', [[0, 1]], b'1\n0\n', False),
        ('非零零操作', [[7]], b'0\n', False),
        ('操作不足', [[2, 6, 10]], b'1\n6\n', False),
        ('次数负数', [[0]], b'-2\n', False),
        ('超过 40 次', [[0]], b'41\n' + b'0 ' * 41, False),
        ('折叠位置负数', [[0]], b'1\n-1\n', False),
        ('折叠位置超上界', [[0]], b'1\n1000000001\n', False),
        ('缺少操作位置', [[0]], b'1\n', False),
        ('缺少测试用例', [[0], [0]], b'0\n', False),
        ('末尾多余内容', [[0]], b'0\n123\n', False),
        ('无解后多余内容', [[0, 1]], b'-1\n0\n', False),
        ('非整数', [[0]], b'1\n0.0\n', False),
        ('空输出', [[0]], b'', False),
        ('超长整数', [[0]], b'1\n' + b'9' * 10000, False),
    ]
    # 独立逐点计算：构造 [2,6,10] 的另一组操作，避免手写错合法测试。
    a = [2, 6, 10]
    ops = [4, 4, 2]
    for x in ops:
        a = [abs(v - x) for v in a]
    require(not any(a), '回归测试中手写的合法方案有误')
    rng = random.Random(1991)
    for i in range(80):
        cases = [[rng.randrange(7) for _ in range(rng.randint(1, 5))]]
        if i % 3 == 0:
            out = answer(cases)
            expected = True
        else:
            k = rng.randrange(6)
            ops = [rng.randrange(7) for _ in range(k)]
            out = ('{}\n{}\n'.format(k, ' '.join(map(str, ops)))).encode()
            expected = all(fold(v, ops) == 0 for v in cases[0])
        tests.append(('随机输出 {}'.format(i), cases, out, expected))
    infile, outfile, ansfile = [scratch / x for x in ('regression.in', 'regression.out', 'empty.ans')]
    ansfile.write_bytes(b'')
    for name, cases, out, expected in tests:
        require(python_accepts(cases, out) == expected, 'Python 校验器回归失败：' + name)
        infile.write_bytes(encode(cases))
        outfile.write_bytes(out)
        native_check(checker_exe, infile, outfile, ansfile, expected)
    bad_inputs = [b'0\n', b'10001\n', b'1\n0\n', b'1\n1\n-1\n',
                  b'1\n1\n1000000001\n', b'1\n2\n0\n', b'1\n1\n0\n1\n',
                  encode([[0] * 100001, [0] * 100000])]
    for raw in bad_inputs:
        try:
            parse_input(raw)
        except ValueError:
            continue
        raise AssertionError('输入校验器放过非法输入')
    return len(tests), len(bad_inputs)


def fold(v, ops):
    for x in ops:
        v = abs(v - x)
    return v


def wrong_construct(a, mode):
    mixed = len({x & 1 for x in a}) > 1
    if mode == 'always_impossible':
        return None
    if mode == 'always_zero_steps':
        return []
    if mode == 'sum_parity' and sum(a) % 2:
        return None
    if mode == 'reject_odd' and a[0] % 2:
        return None
    if mode == 'reject_zero' and 0 in a:
        return None
    if mode == 'endpoints_only':
        if (a[0] ^ a[-1]) & 1:
            return None
    elif mixed:
        return None
    if mode == 'equal_zero_steps' and min(a) == max(a):
        return []
    ops = []
    limit = 29 if mode == 'only_29_steps' else 40
    for _ in range(limit):
        if not any(a):
            break
        if mode == 'mean':
            x = sum(a) // len(a)
        elif mode == 'maximum':
            x = max(a)
        else:
            x = (min(a) + max(a)) // 2
        ops.append(x)
        a = [v - x if mode == 'no_absolute_value' else abs(v - x) for v in a]
    return ops


def mutations(checker_exe, scratch):
    cases = parse_input((ROOT / 'private' / 'data' / '02-boundaries.in').read_bytes())
    modes = ['always_impossible', 'always_zero_steps', 'sum_parity', 'reject_odd',
             'reject_zero', 'endpoints_only', 'equal_zero_steps', 'only_29_steps',
             'mean', 'maximum', 'no_absolute_value']
    infile = scratch / 'mutant.in'
    outfile = scratch / 'mutant.out'
    ansfile = scratch / 'empty.ans'
    ansfile.write_bytes(b'')
    result = []
    for mode in modes:
        for a in cases:
            ops = wrong_construct(a[:], mode)
            out = b'-1\n' if ops is None else ('{}\n{}\n'.format(
                len(ops), ' '.join(map(str, ops)))).encode()
            if not python_accepts([a], out):
                infile.write_bytes(encode([a]))
                outfile.write_bytes(out)
                native_check(checker_exe, infile, outfile, ansfile, False)
                result.append({'mutant': mode, 'killed': True, 'counterexample': a})
                break
        else:
            raise AssertionError('未能拦截典型错解：' + mode)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--cpp', type=Path, required=True)
    parser.add_argument('--checker', type=Path, required=True)
    parser.add_argument('--scratch', type=Path, required=True)
    args = parser.parse_args()
    cpp, checker_exe, scratch = args.cpp.resolve(), args.checker.resolve(), args.scratch.resolve()
    require(cpp.is_file() and checker_exe.is_file(), '请先编译 C++ 标程与校验器')
    scratch.mkdir(parents=True, exist_ok=True)
    report = {'python': platform.python_version(), 'platform': platform.platform(), 'files': []}
    manifest = json.loads((ROOT / 'private' / 'data' / 'manifest.json').read_text(encoding='utf-8'))
    names = {row['name'] for row in manifest['files']}
    require(names == {p.stem for p in (ROOT / 'private' / 'data').glob('*.in')}, '数据目录与清单不一致')
    max_ops = 0
    for row in manifest['files']:
        name = row['name']
        infile = ROOT / 'private' / 'data' / (name + '.in')
        ansfile = infile.with_suffix('.ans')
        raw, jury = infile.read_bytes(), ansfile.read_bytes()
        require(hashlib.sha256(raw).hexdigest() == row['input_sha256'], '输入哈希不一致')
        require(hashlib.sha256(jury).hexdigest() == row['answer_sha256'], '答案哈希不一致')
        cases = parse_input(raw)
        check_output(cases, jury)
        out, py_time = run_solution([sys.executable, str(ROOT / 'private' / 'solutions' / 'std.py')], raw)
        check_output(cases, out)
        pyfile = scratch / (name + '.python.out')
        pyfile.write_bytes(out)
        native_check(checker_exe, infile, pyfile, ansfile, True)
        tokens = iter(map(int, out.split()))
        for _ in cases:
            k = next(tokens)
            if k >= 0:
                max_ops = max(max_ops, k)
                for _ in range(k):
                    next(tokens)
        other, cpp_time = run_solution([str(cpp)], raw)
        check_output(cases, other)
        cppfile = scratch / (name + '.cpp.out')
        cppfile.write_bytes(other)
        native_check(checker_exe, infile, cppfile, ansfile, True)
        report['files'].append({'name': name, 't': len(cases), 'sum_n': sum(map(len, cases)),
                                'python_seconds': round(py_time, 4), 'cpp_seconds': round(cpp_time, 4),
                                'both_solutions_both_checkers': 'passed'})
        print('{}：两份标程、两套校验器通过；Python {:.3f} 秒'.format(name, py_time), flush=True)
    sample_cases = parse_input((ROOT / 'public' / 'sample.in').read_bytes())
    sample_output = (ROOT / 'public' / 'sample.out').read_bytes()
    check_output(sample_cases, sample_output)
    native_check(checker_exe, ROOT / 'public' / 'sample.in', ROOT / 'public' / 'sample.out',
                 ROOT / 'private' / 'data' / '01-sample.ans', True)
    state_count, reachable = brute_states()
    checker_count, validator_count = regressions(checker_exe, scratch)
    require(max_ops <= 31, '全量测试中 Python 构造超过已证明的 31 次上界')
    report.update({'status': 'passed', 'input_files': len(names),
                   'total_cases': sum(r['t'] for r in report['files']),
                   'total_elements': sum(r['sum_n'] for r in report['files']),
                   'max_python_operations': max_ops,
                   'brute_force_states': state_count, 'brute_force_reachable': reachable,
                   'checker_regressions': checker_count, 'invalid_input_regressions': validator_count,
                   'mutations': mutations(checker_exe, scratch),
                   'sample_output': 'passed',
                   'max_python_seconds': max(r['python_seconds'] for r in report['files'])})
    (ROOT / 'private' / 'verification.json').write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('全部验证通过；结果写入 private/verification.json', flush=True)


if __name__ == '__main__':
    main()
