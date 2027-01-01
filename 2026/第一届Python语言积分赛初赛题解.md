# 第一届 Python 语言积分赛初赛题解

## A. 声压级

_出题人：JYT_

直接计算并输出即可。
```py
from math import log10

buf = input().split()
p, t = float(buf[0]), buf[1]
print(round(log10(p / (.02 if t == '1' else .001)) * 20))
```

## B. A + B 问题 II

_出题人：JYT_

Python 的 `int` 类型以二进制（更准确地说，$2^{30}$ 进制），而将十进制转为二进制的过程在 Python 3.12 之前使用 $\Theta(n^2)$ 算法，虽然 $n^2$ 前的常系数很小，但将 $200000$ 位的十进制数转为二进制仍然需要 1.7 秒左右。（这可能导致安全问题，因此 Python 3.11 起字符串转整数在基数不是 $2$ 的幂次时有默认位数上限 $4300$，超出上限会直接报错。Python 3.12 起改用了一个 $O(n^{1.58})$ 的算法，但位数上限仍保留。）

因此，此题需要保留十进制数码并基于十进制（或 $10^k$ 进制）进行计算。

```py
LEN = 200001

class BigInt:
    def __init__(self, s=''):
        self.sign = 1 if s.startswith('-') else 0
        l = len(s) - self.sign
        self.a = [ord(s[i]) - 48 for i in range(len(s) - 1, self.sign - 1, -1)]
        self.a += [0 for _ in range(LEN - l)]

    def __str__(self):
        s = '' if self.sign == 0 else '-'
        started = False
        for i in range(LEN - 1, -1, -1):
            if self.a[i] > 0:
                started = True
            if started:
                s += chr(self.a[i] + 48)
        if not started:
            s += '0'
        return s
    
    def __add__(self, other):
        res = BigInt()
        if self.sign == other.sign:
            res.sign = self.sign
            for i in range(LEN):
                res.a[i] += self.a[i] + other.a[i]
                if res.a[i] >= 10:
                    res.a[i + 1] = 1
                    res.a[i] -= 10
        else:
            if self.sign == 1:
                self, other = other, self
            # self.sign = 0, other.sign = 1
            for i in range(LEN - 1, -1, -1):
                if self.a[i] < other.a[i]:
                    res.sign = 1
                    self, other = other, self
                    break
                elif self.a[i] > other.a[i]:
                    break
            # |res| = |self| - |other|
            for i in range(LEN):
                res.a[i] += self.a[i] - other.a[i]
                if res.a[i] < 0:
                    res.a[i + 1] = -1
                    res.a[i] += 10
        return res

a, b = map(BigInt, input().split())
print(a + b)
```

### 延伸阅读

[1] [CVE-2020-10735: Prevent DoS by large int<->str conversions](https://github.com/python/cpython/issues/95778)\
[2] [Int/str conversions broken in latest Python bugfix releases](https://discuss.python.org/t/int-str-conversions-broken-in-latest-python-bugfix-releases/18889)

### 致歉

出题的时候没有考虑到 `decimal` 的问题。使用 `decimal` 类型来保留十进制，时间复杂度的确是线性的，但是它的速度很慢，刚好超出了 1 s 的时间限制。如果出题的时候想到了 `decimal`，可能就不出这道题了。

我没有在题面上强调 Python 版本，到比赛后半段才加上去（顺便加了一些提示），这导致使用 3.12 或以上版本的 Python 的选手可能会认为只需要使用 `sys.set_int_max_str_digits(0)` 解除位数上限即可。

对于以上问题，我向各位选手诚恳道歉。

## C. 折到零

_出题人：CHZ_

### 什么情况下无解

一次操作后，有

$$
|a_i-x|\equiv a_i-x\pmod 2
$$

两个数原来奇偶性不同，操作后依然奇偶性不同。因此，初始坐标中只要同时出现奇数和偶数，就不可能把它们都变成 $0$。

下面证明，所有坐标奇偶性相同时一定有解。

### 每次在中点折叠

设当前最小坐标为 $l$，最大坐标为 $r$，选择

$$
x=\left\lfloor\frac{l+r}{2}\right\rfloor
$$

所有坐标都在 $[l,r]$ 内，操作后的最大坐标不会超过

$$
\left\lceil\frac{r-l}{2}\right\rceil
\le \left\lceil\frac r2\right\rceil
$$

每次操作仍会让所有坐标保持相同的奇偶性。

由于 $r\le10^9<2^{30}$，至多进行 $30$ 次这样的操作后，最大坐标不超过 $1$。此时所有坐标奇偶性相同，所以要么全为 $0$，要么全为 $1$。后一种情况再选择一次 $x=1$ 即可。

因此，最多 $31$ 次操作便能完成，满足不超过 $40$ 次的要求。算法在全零时立即停止即可；所有数相等但非零时，选择这个数，下一步就会结束。

每次选取的 $x$ 都位于当前最小值和最大值之间，自然满足 $0\le x\le10^9$。

```py
def solution():
    input()
    a = list(map(int, input().split()))
    ans = []
    for _ in range(31):
        x = (min(a) + max(a)) >> 1
        a = [abs(y - x) for y in a]
        ans.append(x)
    if any(a):
        print('-1')
    else:
        print(31)
        print(*ans)

T = int(input())
for _ in range(T):
    solution()
```

### 另一种独立构造

依次选择 $2^{29},2^{28},\ldots,2,1$。

## D. 几何题

_出题人：JYT_

设 $PQ$ 与圆 $\omega$ 相切于点 $C$，且 $PC=x$。设圆 $\omega$ 的半径为 $r$，则要求的长度 $AB=2r$。

由于 $\angle OBQ=90^\circ$，$QB$ 与圆 $\omega$ 相切，切点为 $B$。而 $QC$ 与圆 $\omega$ 相切于点 $C$，因此 $QC=QB=b$。于是 $PQ=PC+QC=x+b$。

因为 $\angle PCO=\angle PBQ=90^\circ$，且 $\triangle PCO$ 与 $\triangle PBQ$ 共用一个内角，所以 $\triangle PCO \sim \triangle PBQ$，于是有
$$
\frac{PC}{PB}=\frac{CO}{BQ}=\frac{PO}{PQ}
$$
即
$$
\frac{x}{2r+a}=\frac{r}{b}=\frac{r+a}{x+b}
$$
消去 $x$，化简得
$$
2r^3+ar^2-ab^2=0
$$
记上式左边为 $f(r)$。$f(r)$ 在 $\mathbf R$ 上连续，由于
$$
f'(r)=6r^2+2ar=6r\left(r+\frac{a}3\right)
$$
在 $(0,+\infty)$ 上为正，$f(r)$ 在 $[0,+\infty)$ 上单调递增。而 $f(0)=-ab^2<0,\ f(b)=2b^3>0$，因此 $f(r)=0$ 在 $(0,b)$ 上有唯一的根。用二分法找到这个根，它就是要求的半径 $r$。输出这个根的 $2$ 倍即可。

二分法求根最好的写法是迭代一个足够且固定的次数，这样既可以保证结果准确，又可以避免计算 `ri - le` 等容易产生精度问题的表达式。

```py
a, b = map(int, input().split())
le, ri = 0, b
for _ in range(100):
    mid = (le + ri) / 2
    if 2*mid*mid*mid + a*mid*mid - a*b*b < 0:
        le = mid
    else:
        ri = mid
print(ri * 2)
```

### 彩蛋

本题来源：
> 問：有圓城，不知周徑，四門中開，北外三里有喬木，出南門便折東門九里，乃見木，欲知城周徑各幾何？\
> 答曰：徑九里，周二十七里。\
> 術曰：以勾股夕桀求之。一為從隅，五因北外里為從七亷，置北里冪八因為從五亷，以北里冪為正率，以東行冪為負率，二率差四因，乗北里為益從三亷，倍負率成五亷為益上亷，以北里乗上亷為實，開玲瓏九乗方，得數自乗為徑，以三因徑得周。\
> ——秦九韶《數書九章》（1247）

秦九韶列了一个十次方程，不过是以直径的平方根为未知数列的，所以实际上列的是五次方程。没有人知道这是怎么列出来的（一个猜想见[这里](https://jsci.cnu.edu.cn/qkll/a2021n/d4q/20210823SDSX202104004.html)），但列出五次方程说明他一定没有利用好几何关系，尤其是切线长。

## E. 排列

_出题人：JYT_

在下面所有时间复杂度分析中，认为位数与 $n!$ 的位数同阶的整数的加法、减法、比较、乘以小整数的时间是 $\Theta(n)$。

先考虑如果没有 $p$ 出现在 $q$ 之前的限制应该怎么做。如果算出了排列的第一个数 $x$，剩下的任务就是求 $\{1,2,\cdots,n\}\setminus\{x\}$ 的第 $c-\Delta$ 小的排列，其中 $\Delta$ 为 $\{1,2,\cdots,n\}$ 的满足第一个数小于 $x$ 的排列的数量，即 $(x-1)\cdot(n-1)!$。这是一个递归的过程，可以形式化地写出来：记 $f(S,c)$ 为集合 $S$ 的第 $c$ 小的排列，则
$$
f(S,c)=\left[S(b(|S|,c))\right]+f\left(S_{-b(|S|,c)},\,c-\sum_{i=1}^{b(|S|,c)-1}u(|S|,i)\right)
$$
其中方括号表示序列，$+$ 表示序列的拼接，$S(i)$ 表示集合 $S$ 的第 $i$ 小的元素，$S_{-i}$ 表示 $S\setminus\{S(i)\}$，$u(n,i)$ 为一个 $n$ 元集合 $S$ 的以 $S(i)$ 开头的排列的数量，且
$$b(n,c):=\min\left\{t:\ \sum_{i=1}^{t}u(n,i)\ge c\right\}$$
$b(n,c)$ 的含义是：对于任意 $n$ 元集合 $S$，$S$ 的第 $c$ 小的排列以 $S(b(n,c))$ 开头。显然，$u(n,i)=(n-1)!$；设置参数 $i$ 是为了与后面的讨论统一。

接下来，考虑加上 $p$ 出现在 $q$ 之前的限制之后是否有类似的递归表达式。为了方便，将限制“$S(k)$ 出现在 $S(l)$ 之前”记作 $(k,l)$。记 $f(S,c,k,l)$ 为集合 $S$ 的第 $c$ 小的满足限制 $(k,l)$ 的排列，则
$$
f(S,c,k,l)=[S(b)]+f\left(S_{-b},\,c-\sum_{i=1}^{b-1}u(|S|,i,k,l),\,r\left(S_{-b},S(k)\right),\,r\left(S_{-b},S(l)\right)\right)
$$
其中 $r(T,p)$ 表示 $p$ 在集合 $T$ 的元素中的排位（即有 $T(r(T,p))=p$），$u(n,i,k,l)$ 表示一个 $n$ 元集合 $S$ 的以 $S(i)$ 开头且满足限制 $(k,l)$ 的排列的数量，且
$$
b:=b(|S|,c,k,l),\\
b(n,c,k,l) :=\min\left\{t:\ \sum_{i=1}^{t}u(n,i,k,l)\ge c\right\}
$$
$b(n,c,k,l)$ 的含义是：对于任意 $n$ 元集合 $S$，$S$ 的第 $c$ 小的满足限制 $(k,l)$ 的排列以 $S(b(n,c,k,l))$ 开头。

我们需要计算 $u(n,i,k,l)$。分类讨论：
- 若 $i=l$：以 $S(l)$ 开头的排列不可能满足 $S(k)$ 出现在 $S(l)$ 之前，故此时 $u(n,i,k,l)=0$。
- 若 $i=k$：以 $S(k)$ 开头的排列一定满足 $S(k)$ 出现在 $S(l)$ 之前，故此时 $u(n,i,k,l)=(n-1)!$。
- 若 $i\ne k$ 且 $i\ne l$：此时，以 $S(i)$ 开头的排列恰好一半满足 $S(k)$ 出现在 $S(l)$ 之前（想一想为什么），故此时 $u(n,i,k,l)=(n-1)!/2$。

于是我们得到了一个算法。我们使用上面的递归表达式计算 $f(S,c,k,l)$。我们首先要计算 $b=b(|S|,c,k,l)$ 和 $c':=c-\sum_{i=1}^{b-1}u(|S|,i,k,l)$，它们可以通过给 $c$ 不断减去 $u(|S|,i,k,l),\ i=1,2,\cdots$ 直到 $c\le u(|S|,i,k,l)$ 来计算。如果预处理阶乘，计算 $b$ 和 $c'$ 的过程需要 $\Theta(n^2)$ 时间（进行 $\Theta(n)$ 次大整数减法）。有了 $b$ 和 $c'$，只需要再递归地计算 $f(S_{-b},\,c',\,r\left(S_{-b},S(k)\right),\,r\left(S_{-b},S(l)\right))$，再在前面拼接 $[S(b)]$，就得到了 $f(S,c,k,l)$。

当 $|S|=n$ 时，上面的递归算法的时间 $T_1(n)$ 满足 $T_1(n)=T_1(n-1)+\Theta(n^2)$，于是 $T_1(n)=\Theta(n^3)$。虽然 $n^3$ 前面的常系数很小，这仍然无法通过本题。这个算法的瓶颈在于 $b$ 和 $c'$ 的计算，我们考虑优化它。注意到 $u(n,i,k,l)$ 总是 $(n-1)!/2$ 的倍数，定义 $v(n,i,k,l):=u(n,i,k,l)/((n-1)!/2)$，则
$$
v(n,i,k,l)=\begin{cases}
0,&i=l\\
2,&i=k\\
1,&其他
\end{cases}
$$
于是
$$
\begin{align*}
\sum_{i=1}^tu(n,i,k,l)&=\frac{(n-1)!}2\cdot\sum_{i=1}^tv(n,i,k,l)\\
&=\frac{(n-1)!}{2}\cdot\begin{cases}
t+[k\le t<l], & k<l\\
t-[l\le t<k], & k>l
\end{cases}\\
&=\frac{(n-1)!}{2}\cdot(t+[k\le t<l]-[l\le t<k])
\end{align*}
$$
其中的方括号为 [Iverson 括号](https://handwiki.org/wiki/Iverson_bracket)。于是
$$
\begin{align*}
b(n,c,k,l)&:=\min\left\{t:\ \sum_{i=1}^{t}u(n,i,k,l)\ge c\right\}\\
&=\min\left\{t\in\mathbf N:\ \frac{c}{(n-1)!/2}\le t+[k\le t<l]-[l\le t<k]\right\}\\
&=\min\left\{t\in\mathbf N:\ \left\lceil\frac{c}{(n-1)!/2}\right\rceil\le t+[k\le t<l]-[l\le t<k]\right\}
\end{align*}
$$
上式在已预处理阶乘的前提下可在 $\Theta(n)$ 内计算。计算出 $b$ 之后，$c'$ 可根据
$$
c':=c-\sum_{i=1}^{b-1}u(|S|,i,k,l)=c-\frac{(|S|-1)!}2\cdot(b-1+[k<b\le l]-[l<b\le k])
$$
在 $\Theta(n)$ 内计算。至此，我们将计算 $b$ 和 $c'$ 的时间从 $\Theta(n^2)$ 优化到了 $\Theta(n)$。现在，递归算法的时间 $T(n)$ 满足 $T(n)=T(n-1)+\Theta(n)$，于是 $T(n)=\Theta(n^2)$。

上面漏掉了一个问题：当 $b=k$ 时，排列以 $S(k)$ 开头，剩下的 $|S|-1$ 个未选择的元素里已经没有 $S(k)$ 了，这时限制就解除了，递归式就应该改为
$$
f(S,c,k,l)=[S(k)]+f\left(S_{-k},\,c-\sum_{i=1}^{k-1}u(|S|,i,k,l)\right)
$$
而 $b=l$ 的情况是不存在的（想一想为什么），不需要考虑。显然这个特殊处理没有增加算法的时间复杂度。

预处理阶乘的时间也是 $\Theta(n^2)$ 的，于是我们得到了总时间复杂度为 $\Theta(n^2)$ 的算法。

以下代码使用递归，如果你喜欢，也可以改为非递归写法。

```py
import operator, sys
from itertools import accumulate

sys.setrecursionlimit(2000)

class Solver:
    def __init__(self, n, p, q, c):
        self.n, self.p, self.q, self.c = n, p, q, c
        self.__fac = list(accumulate(range(1, n + 1), operator.mul, initial=1))

    def __solve(self, nums, c, constr=None):
        n = len(nums)
        if constr is None:
            if n == 1:
                return nums
            x = c // self.__fac[n - 1]
            return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*self.__fac[n - 1])
        else:
            if n == 2:
                return [nums[constr[0]], nums[constr[1]]]
            block = self.__fac[n - 1] >> 1
            x = c // block
            if constr[0] < constr[1]:
                if x < constr[0]:
                    return [nums[x]] + self.__solve(
                        nums[:x] + nums[x+1:], c - x*block, (constr[0] - 1, constr[1] - 1)
                    )
                elif x <= constr[0] + 1:
                    return [nums[constr[0]]] + self.__solve(
                        nums[:constr[0]] + nums[constr[0]+1:], c - constr[0]*block
                    )
                elif x <= constr[1]:
                    return [nums[x-1]] + self.__solve(
                        nums[:x-1] + nums[x:], c - x*block, (constr[0], constr[1] - 1)
                    )
                else:
                    return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*block, constr)
            else:
                if x < constr[1]:
                    return [nums[x]] + self.__solve(
                        nums[:x] + nums[x+1:], c - x*block, (constr[0] - 1, constr[1] - 1)
                    )
                elif x < constr[0] - 1:
                    return [nums[x+1]] + self.__solve(
                        nums[:x+1] + nums[x+2:], c - x*block, (constr[0] - 1, constr[1])
                    )
                elif x <= constr[0]:
                    return [nums[constr[0]]] + self.__solve(
                        nums[:constr[0]] + nums[constr[0]+1:], c - (constr[0]-1)*block
                    )
                else:
                    return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*block, constr)

    def solve(self):
        return self.__solve(list(range(1, self.n + 1)), self.c - 1, (self.p - 1, self.q - 1))

n, p, q, c = map(int, input().split())
print(*Solver(n, p, q, c).solve())
```

## E. 排列（由 DeepSeek 生成的题解）

设 $A$ 为剩余可用数字按升序排列的列表，记 $A(i)$ 为 $A$ 的第 $i$ 个元素（$1\le i\le |A|$），$A_{-i}:=A$ 删去 $A(i)$ 后的列表；记 $r_A(x)$ 为 $x$ 在 $A$ 中的排位，即 $A(r_A(x))=x$。设 $m$ 为剩余待填位置数，$\sigma\in\{0,1\}$ 表示 $p$ 是否已被放置。

初始 $A=(1,2,\cdots,n)\setminus\{q\}$（按升序），$m=n$，$\sigma=0$。注意 $\sigma=0$ 时 $|A|=m-1$，$\sigma=1$ 时 $|A|=m$。

$\sigma=0$ 时 $q$ 被隐式保留而不出现在 $A$ 中：若当前位选择 $q$，则 $q$ 已位于 $p$ 之前，违反限制。故此时当前位的候选仅为 $A$ 的元素；$q$ 在 $p$ 出现后才被放回 $A$。

**情形 $\sigma=1$**：限制已解除。每个候选 $A(i)$ 对应的排列数为 $(m-1)!$。令 $B=(m-1)!$、$h=\lceil c/B\rceil$，选择 $A(h)$，令 $c\gets c-(h-1)B$、$A\gets A_{-h}$、$m\gets m-1$。

**情形 $\sigma=0$ 且 $m=2$**：此时 $|A|=1$ 且 $A=\{p\}$，唯一合法延续为 $[p,q]$。故输出 $p$，令 $A\gets\{q\}$、$m\gets 1$、$\sigma\gets 1$。

**情形 $\sigma=0$ 且 $m\ge 3$**：记 $k=r_A(p)$、$B=(m-1)!/2$。对每个候选 $A(i)$，以 $A(i)$ 开头且满足限制的排列数 $u_i$ 为
$$
u_i=\begin{cases}B,& i\ne k,\\ 2B,& i=k.\end{cases}
$$
理由：$i=k$ 时首位为 $p$，限制立即满足，剩余 $m-1$ 位任意排列，共 $(m-1)!=2B$ 个；$i\ne k$ 时首位既非 $p$ 也非 $q$（因 $q\notin A$），剩余 $m-1\ge 2$ 个待填数字含 $p$ 与 $q$，由"交换 $p$ 与 $q$"的固定点自由对合，合法排列恰占一半，共 $(m-1)!/2=B$ 个。

记累计和 $\Phi(t):=\sum_{i=1}^{t}u_i=tB+[t\ge k]\,B$（方括号为 Iverson 括号，条件成立为 $1$，否则为 $0$）。令 $b:=\min\{t:\Phi(t)\ge c\}$、$c':=c-\Phi(b-1)$。置 $h:=\lceil c/B\rceil$，分类得
$$
b=\begin{cases}h,& c\le (k-1)B,\\ k,& (k-1)B<c\le (k+1)B,\\ h-1,& c>(k+1)B,\end{cases}
\qquad
c'=\begin{cases}c-(b-1)B,& b<k,\\ c-(k-1)B,& b=k,\\ c-bB,& b>k.\end{cases}
$$
（$b<k$ 时 $b-1<k$，故 $\Phi(b-1)=(b-1)B$；$b>k$ 时 $b-1\ge k$，故 $\Phi(b-1)=(b-1)B+B=bB$；$b=k$ 时 $\Phi(k-1)=(k-1)B$。）

于是：

- 若 $b\ne k$：输出 $A(b)$，令 $A\gets A_{-b}$、$m\gets m-1$、$c\gets c'$，$\sigma$ 保持 $0$。
- 若 $b=k$：输出 $p$，令 $A\gets A_{-k}\cup\{q\}$（按升序插入），$m\gets m-1$、$c\gets c'$、$\sigma\gets 1$。

**复杂度**：预处理阶乘需 $n$ 次大整数乘小整数，每次 $\Theta(n)$，共 $\Theta(n^2)$。每层至多一次大整数除法、若干大整数乘/减与小整数运算，共 $\Theta(n)$；在 $A$ 中查找 $p$ 的排位、删除或插入元素为 $\Theta(n)$ 的数组操作。共 $n$ 层，故总时间复杂度 $\Theta(n^2)$，空间复杂度 $\Theta(n^2)$。$n\le 1555$ 时可行。
```py
import sys
import bisect


def solve():
    data = sys.stdin.read().split()
    n, p, q, c = map(int, data)

    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i

    candidates = [x for x in range(1, n + 1) if x != q]

    p_appeared = False
    answer = []

    for pos in range(n):
        remaining = n - pos

        if p_appeared:
            block = fact[remaining - 1]
            index = (c - 1) // block
            c -= block * index

            answer.append(candidates[index])
            candidates.pop(index)

        elif remaining == 2:
            answer.append(p)
            candidates = [q]
            p_appeared = True

        else:
            block = fact[remaining - 1] // 2
            p_index = candidates.index(p)

            if c <= block * p_index:
                index = (c - 1) // block
                c -= block * index

                answer.append(candidates[index])
                candidates.pop(index)

            else:
                c -= block * p_index

                if c <= block * 2:
                    answer.append(p)
                    candidates.pop(p_index)
                    p_appeared = True
                    bisect.insort(candidates, q)

                else:
                    c -= block * 2
                    index = (c - 1) // block
                    c -= block * index

                    target_index = p_index + 1 + index
                    answer.append(candidates[target_index])
                    candidates.pop(target_index)

    print(*answer)


if __name__ == "__main__":
    solve()
```