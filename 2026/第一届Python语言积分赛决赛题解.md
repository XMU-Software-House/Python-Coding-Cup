# 第一届 Python 语言积分赛初赛题解

## A. 凸四边形

_出题人：JYT_

按题意模拟即可。

```py
points = [(0, 0) for _ in range(6)]
for i in range(1, 5):
    points[i] = tuple(map(int, input().split()))
points[0], points[5] = points[4], points[1]
def vec(p, q):
    return q[0] - p[0], q[1] - p[1]
def cross(a, b):
    return a[0]*b[1] - a[1]*b[0]
pos = cross(vec(points[0], points[1]), vec(points[1], points[2])) > 0
ok = (
    (cross(vec(points[i-1], points[i]), vec(points[i], points[i+1])) > 0) == pos
    for i in range(2, 5)
)
print('Yes' if all(ok) else 'No')
```

## B. 神奇数制

_出题人：JYT_

注意到
$$\left\lceil\dfrac{n}{26}\right\rceil=\left\lfloor\dfrac{n-1}{26}\right\rfloor+1$$
而根据 $S(n)$ 的定义式，$S\left(\left\lfloor(n-1)/26\right\rfloor\right)$ 就是 $S(n)$ 去掉最后一个字母得到的字符串（规定 $S(0)$ 为空串）。令 $m=\left\lfloor(n-1)/26\right\rfloor
$，问题转化为已知 $S(m)$ 求 $S(m+1)$，即在神奇数制下求非负整数的后继。以下用 $f(T)$ 表示 $S(m+1)$，其中 $m$ 为满足 $S(m)=T$ 的非负整数 $m$。

考虑用一种“暴力”的方法得到 $f(T)$ 的递归表达式。事实上，若 $S(m)=T$，则根据 $S(\cdot)$ 的递推式，在规定 $S(0)$ 为空串的前提下，有
$$
S(m)=\begin{cases}
空串,&m=0\\
S\left(\left\lfloor\frac{m-1}{26}\right\rfloor\right)+c((m-1)\bmod26+1),&m\ge 1
\end{cases}\\
S(m+1)=S\left(\left\lfloor\frac{m}{26}\right\rfloor\right)+c(m\bmod26+1)
$$
比较 $S(m)$ 与 $S(m+1)$，可知当 $m\ge1$ 时：
- 若 $m\bmod 26\ne 0$，则 $f(T)=S(m+1)$ 除最后一个字符外与 $T=S(m)$ 相同，而 $f(T)$ 的最后一个字符是 $T$ 的最后一个字符在英文字母表上的后继。
- 若 $m\bmod 26=0$，则 $f(T)=S(m+1)=S\left(\left\lfloor\frac{m-1}{26}\right\rfloor+1\right)+\mathtt{A}=f(S(\left\lfloor\frac{m-1}{26}\right\rfloor))+\mathtt{A}$。而 $S\left(\lfloor\frac{m-1}{26}\rfloor\right)$ 又是将 $S(m)$ 去掉一个字母得到的字符串。

于是我们得到了 $f(T)$ 的递归表达式。记 $\operatorname{trim}(S)$ 为 $S$ 去掉最后一个字符得到的字符串，$\operatorname{end}(S)$ 表示 $S$ 的最后一个字符，$\operatorname{succ}(c)$ 表示字母 $c$ 在英文字母表上的后继，则
$$
f(T)=\begin{cases}
\mathtt A,&\text{$T$ 为空串}\\
\operatorname{trim}(T)+\operatorname{succ}(\operatorname{end}(T)),&\text{$T$ 非空且 $\operatorname{end}(T)\ne\mathtt Z$}\\
f(\operatorname{trim}(T))+\mathtt A,&\text{$T$ 非空且 $\operatorname{end}(T)=\mathtt Z$}
\end{cases}
$$
设 $T$ 的末尾的连续 $\mathtt Z$ 的数量是 $k$，并记 $T'$ 为 $T$ 去掉这 $k$ 个连续 $\mathtt Z$ 得到的字符串。考虑用上面的递归表达式计算 $f(T)$ 的过程，可知（用 $\mathtt A\times x$ 表示由 $x$ 个 $\mathtt A$ 组成的字符串）：
- 若 $T'$ 非空，则 $f(T)=\operatorname{trim}(T')+\operatorname{succ}(\operatorname{end}(T'))+\mathtt A\times k$；
- 若 $T'$ 为空（即 $k$ 为 $T$ 的长度），则 $f(T)=A\times(k+1)$。

于是我们有了在线性时间内计算 $f(T)$ 的算法。

回到原问题：对于输入的字符串 $S$，输出 $f(\operatorname{trim}(S))$ 即可，运行时间为 $\Theta(|S|)$。

```py
s = input()
pos = len(s) - 2
while pos >= 0 and s[pos] == 'Z':
    pos -= 1
if pos == -1:
    print('A' * len(s))
else:
    print(s[:pos] + chr(ord(s[pos]) + 1) + 'A' * (len(s) - 2 - pos))
```

**注**：“神奇数制”其实就是 Excel 列号的命名方式。

**出题人致歉**：没有在题目中说明公式中 $+$ 号的含义，可能给部分选手造成了困扰，对此我深感抱歉。

## C. 第 k 大子集和

_出题人：Bleeding_

排在第 $k$ 大的子集和 $S_k$ 之后的 $2^n-k$ 个子集和都是互不相同的非负整数。小于 $S_k$ 的非负整数只有 $S_k$ 个，因此 $S_k\ge 2^n-k$。

取 $A=\{2^0,2^1,\ldots,2^{n-1}\}$。选择子集等价于确定一个 $n$ 位二进制整数的各位，因此子集和恰好是 $0,1,\ldots,2^n-1$，且每个值出现一次。第 $k$ 大为 $2^n-k$，达到了上述下界。

$2^n\bmod 998244353$ 可直接用 `pow` 函数计算，该函数使用乘法次数为 $\Theta(\log n)$ 的快速幂算法。也可手动实现这一算法。

```py
MOD = 998244353

n, k = map(int, input().split())
print((pow(2, n, MOD) - k) % MOD)
```

## D. 运算的抉择

_出题人：LZH_

对任意非负整数 $(x,y)$，有
$$x+y=(x\lor y)+(x\land y)\ge x\lor y$$
因此，每一步的结果都不会超过对应的前缀和。一旦某一步低于前缀和，后面即使全用加法也无法追平。全用加法可以达到序列总和，所以最优方案的每一步都必须等于当前前缀和。

用 `pre` 记录运算前的前缀和。处理 `a[i]` 时，若 `(pre & a[i]) == 0`，按位或与加法的结果相等，两种操作都能保持最优，方案数乘 $2$。否则只有加法可选。随后将 `pre` 更新为 `pre + a[i]`。

判断条件也可以直接写成 `pre + a[i] == (pre | a[i])`。

在求 $2^k\bmod (10^9+7)$ 的方法所用时间不超过 $\Theta(k)$ 的前提下，时间复杂度为 $\Theta(n)$。
```python
MOD = 10**9 + 7

n = int(input())
a = [int(i) for i in input().split()]
pre = a[0]
ways = 1
for i in range(1, n):
    if (pre & a[i]) == 0:
        ways = ways * 2 % MOD
    pre += a[i]
print(ways)
```


## E. 七元组

_出题人：JYT_

考虑使用[“在中间相遇”方法](https://oi-wiki.org/search/bidirectional/#meet-in-the-middle)：对条件等式进行变形，使左右两边的枚举空间相近且较小；先计算左边的所有可能值，并对每个值记录有多少种变量赋值会得到这个值；再枚举右边的变量赋值，算出对应的右边的值，每算出一个值，查询左边得到这个值的变量赋值种数，并加到答案中。

我们不希望一个变量同时出现在左右两边，因为这会导致左右两边枚举空间都较大。因此，我们尽量不破坏原式的结构。因此，在左边留下繁分数
$$
\frac{b}{c+\frac{d}{e}}
$$
而将其他变量移到右边。顺便对繁分数进行化简，可得
$$
\frac{be}{ce+d}=\frac{g}{f}-a
$$
为了对值进行比较，需要在运算中保留分数。如果以 $\dfrac{g-af}{f}$ 的形式计算右边，且对每组 $(g,f,a)$ 都计算一次 $\gcd(g-af,f)$，则枚举右边的值时需要调用 $nm^2$ 次 `math.gcd`，耗时较长。事实上，出题人想让这种做法超时，但写程序时没有用函数包裹整个程序，[这样的程序运行较慢](https://www.zhihu.com/question/44011219)，以这些程序制定时间限制，便导致上述做法只要用函数包裹整个程序就可以通过。出题人本来希望选手做下面两个优化中的至少一个：
- **优化甲**：$\gcd(g-af,f)$ 就是 $\gcd(g, f)$。外层枚举 $g,f$，对每组 $(g,f)$ 计算 $\gcd(g,f)$ 再枚举 $a$。枚举右边的值时计算 $\gcd$ 的次数减少到 $m^2$。
- **优化乙**：$a\ge\dfrac{g}{f}$ 时等式右边的值不可能与左边的值相同，因此跳过这种情况。枚举右边的值时，计算 $\gcd$ 的次数减少到 $\sim m^2\min\{n,\ln m\}$，做其他计算的次数也减少到 $O(m^2\min\{n,\ln m\})$（想一想为什么）。
- **优化丙**：提前计算任意两个不大于 $\max\{n^2+n,m\}$ 的正整数的 $\gcd$，并存储在表格中。计算 $\gcd$ 的次数减少到 $\sim\max\{n^4,m^2\}$。

采取不同优化方式的程序在 OJ 上的运行时间不同，现记录如下：
|优化情况|计算 $\gcd$ 的总次数|其他计算的时间|是否用函数包裹整个程序|各测试点运行时间最大值|是否通过|
|-----|-----|-----|-----|-----|-----|
|无优化|$\sim n^4+nm^2$|$O(n^4+nm^2)$|否|> 12 s|未通过|
|无优化|$\sim n^4+nm^2$|$O(n^4+nm^2)$|是|9.6 s|通过|
|优化甲|$\sim n^4+m^2$|$O(n^4+nm^2)$|否|10.3 s|通过|
|优化甲|$\sim n^4+m^2$|$O(n^4+nm^2)$|是|7.8 s|通过|
|优化乙|$\sim n^4+m^2\min\{n,\ln m\}$|$O(n^4+m^2\min\{n,\ln m\})$|否|3.0 s|通过|
|优化乙|$\sim n^4+m^2\min\{n,\ln m\}$|$O(n^4+m^2\min\{n,\ln m\})$|是|2.1 s|通过|
|优化甲、乙|$\sim n^4+m^2$|$O(n^4+m^2\min\{n,\ln m\})$|否|3.0 s|通过|
|优化甲、乙|$\sim n^4+m^2$|$O(n^4+m^2\min\{n,\ln m\})$|是|2.0 s|通过|
|优化丙|$\sim\max\{n^4,m^2\}$|$O(n^4+nm^2)$|否|5.8 s|通过|
|优化丙|$\sim\max\{n^4,m^2\}$|$O(n^4+nm^2)$|是|4.0 s|通过|
|优化乙、丙|$\sim\max\{n^4,m^2\}$|$O(n^4+m^2\min\{n,\ln m\})$|否|3.6 s|通过|
|优化乙、丙|$\sim\max\{n^4,m^2\}$|$O(n^4+m^2\min\{n,\ln m\})$|是|2.6 s|通过|

**测试所用的部分程序：**

**优化乙**（总时间 $O(n^4\log n+m^2\log^2 m)$）

```py
import math

n, m = map(int, input().split())
cnt = [[0 for y in range(1641)] for x in range(1601)]
for b in range(1, n + 1):
    for c in range(1, n + 1):
        for d in range(1, n + 1):
            for e in range(1, n + 1):
                num, denom = b * e, c * e + d
                gcd = math.gcd(num, denom)
                cnt[num // gcd][denom // gcd] += 1
ans = 0
for g in range(1, m + 1):
    for f in range(1, m + 1):
        for a in range(1, min(g//f, n) + 1):
            num = g - a*f
            gcd = math.gcd(num, f)
            ans += cnt[num // gcd][f // gcd]
print(ans)
```

**优化甲、乙**（总时间 $O(n^4\log n+m^2\log m)$）

```py
import math

n, m = map(int, input().split())
cnt = [[0 for y in range(1641)] for x in range(1601)]
for b in range(1, n + 1):
    for c in range(1, n + 1):
        for d in range(1, n + 1):
            for e in range(1, n + 1):
                num, denom = b * e, c * e + d
                gcd = math.gcd(num, denom)
                cnt[num // gcd][denom // gcd] += 1
ans = 0
for g in range(1, m + 1):
    for f in range(1, m + 1):
        gcd = math.gcd(g, f)
        for a in range(1, min(g//f, n) + 1):
            num = g - a*f
            ans += cnt[num // gcd][f // gcd]
print(ans)
```

**优化乙、丙**（总时间 $O(n^4\log n+m^2\log m)$）

```py
import math

GCD = [[math.gcd(x, y) for y in range(1641)] for x in range(1641)]

n, m = map(int, input().split())
cnt = [[0 for y in range(1641)] for x in range(1601)]
for b in range(1, n + 1):
    for c in range(1, n + 1):
        for d in range(1, n + 1):
            for e in range(1, n + 1):
                num, denom = b * e, c * e + d
                cnt[num // GCD[num][denom]][denom // GCD[num][denom]] += 1
ans = 0
for g in range(1, m + 1):
    for f in range(1, m + 1):
        for a in range(1, min(g//f, n) + 1):
            num = g - a*f
            ans += cnt[num // GCD[num][f]][f // GCD[num][f]]
print(ans)
```

**出题人致歉**：我为让无优化的做法有可能通过而感到抱歉。