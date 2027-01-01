# 折到零：出题包

这是改编自 [Codeforces 1991C — Absolute Zero](https://codeforces.com/problemset/problem/1991/C) 的完整本地出题包，不是原创题。

## 本次验收

- 24 个隐藏输入文件，共 22,331 个测试用例、3,824,470 个元素。
- Python 中点构造与 C++ 固定序列构造，逐文件通过 Python 和 C++ 两套校验器。
- 1,092 个小值状态的独立状态图搜索与标程一致。
- 105 项校验器回归、8 项非法输入回归、11 类典型错解拦截通过。
- Python 3.13 全量运行；Python 3.8 通过全部 Python 文件语法检查，并实际运行一组包含 1,000 个测试用例、总计 200,000 个元素的数据。
- 本机全量测试中 Python 单文件最慢约 1.68 秒，标程最多使用 30 次操作。详细记录见 `private/verification.json`。

这里的性能只代表本次本机测试，不代表学校评测机的性能。尚未在学校 OJ 上导入或提交。

## 发布与保密

- `public/`：选手题面、样例输入和一种合法样例输出，可以公开。
- `private/`：题解、标程、隐藏数据、校验器、生成器及验证记录，只供出题人使用，比赛结束前不要公开。
- 整个出题包 ZIP 含有隐藏数据和标程，不可直接发给选手。

题面采用用户的中文 Markdown 间距和公式习惯；C++ 实现采用用户的竞赛码风。题面、样例和数据均为本次重新制作。

## 建议评测设置

| 项目 | 设置 |
| --- | --- |
| 时间限制 | 每个输入文件 4 秒，Python 不另行缩短时限 |
| 内存限制 | 256 MiB |
| 输出限制 | 建议 64 MiB |
| 判题类型 | Special Judge / Output Checker，不能用默认文本比较 |
| 输入 | 多组测试，单文件总 $n\le2\times10^5$ |
| 操作次数 | 每个测试用例不超过 40 次 |
| 计分 | 建议普通 ACM 全部通过制；按测试点计分时，各文件等权 |

时限是结合本地验证给出的建议，上线前仍需在学校 OJ 的实际 Python 环境中跑一遍标程。这个 ZIP 是平台无关的源文件与数据包，不冒充某个 OJ 的一键导入格式。

## 文件

```text
public/
  statement.md          选手题面
  sample.in / sample.out
private/
  editorial.md          题解与正确性证明
  solutions/std.py      Python 中点构造标程
  solutions/std.cpp     C++ 独立固定序列构造
  judge/checker.cpp     testlib 标准校验器
  judge/checker.py      不依赖 testlib 的本地校验器
  judge/validator.py    输入合法性校验
  judge/testlib.h       官方 testlib 头文件
  judge/TESTLIB_LICENSE testlib 原始许可
  data/*.in / *.ans     隐藏测试和一种参考方案
  data/manifest.json    逐文件规模、覆盖说明与 SHA-256
  tools/generate.py     固定随机种子的生成器
  tools/verify.py       验证与校验器回归测试
  verification.json    本次验证结果与性能记录
```

## Special Judge 接入

优先使用 `private/judge/checker.cpp`，与同目录 `testlib.h` 一起编译：

```sh
g++ -std=c++17 -O2 private/judge/checker.cpp -o checker
./checker input.in contestant.out jury.ans
```

这是 testlib 的参数顺序：输入文件、选手输出文件、参考答案文件。参考答案文件需要存在，但校验器故意不读取其中的构造结果；它独立检查选手输出。

若平台要求 `.out` 答案后缀，可把对应 `.ans` 文件重命名；不要因为扩展名叫 `.ans` 就改用文本比较器。

本地 Python 校验器：

```sh
python private/judge/checker.py private/data/01-sample.in public/sample.out
python private/judge/validator.py private/data/01-sample.in
```

Python 校验器退出码为 `0`（AC）、`1`（WA）、`2`（调用或输入文件错误）。testlib 也可能将格式错误判作 PE，只要不被接受即可。没有提供学校 OJ 的平台适配器，不能将这两个命令行协议直接当作所有 OJ 的 SPJ 协议。

## 重新生成与验证

需要 Python 3.8 或更新版本；编译 C++ 时需要支持 C++17 的编译器。

```sh
python private/tools/generate.py
g++ -std=c++17 -O2 private/solutions/std.cpp -o std_cpp
g++ -std=c++17 -O2 private/judge/checker.cpp -o checker
python private/tools/verify.py --cpp ./std_cpp --checker ./checker --scratch ./verify-work
```

生成器默认拒绝覆盖已有数据；确需按固定种子重建时使用 `--force`。验证脚本会生成临时的选手输出，保存在指定 scratch 目录；无需将这些中间文件上传至 OJ。

验证包括逐文件输入检查、Python 与 C++ 两种构造分别通过两套校验器、小值状态图搜索、典型错解拦截，以及非法输出、边界次数、额外输出和多测解析回归。

题面 Markdown 的公式是否显示取决于学校 OJ 的渲染器；本包未声称已经在未知平台上完成导入或公式预览。上线时应预览题面，并至少提交一次标程和一次错误程序。

## 第三方代码

`testlib.h` 来自 [MikeMirzayanov/testlib](https://github.com/MikeMirzayanov/testlib)，保留原始 MIT 许可证。固定版本信息见 `private/judge/testlib-source.json`。
