*1 s, 32 MB*

# 神奇数制

## 描述

下文中，$\lfloor x\rfloor$表示不大于$x$的最大整数，$\lceil x\rceil$表示不小于$x$的最小整数，$a\bmod b$表示$a$除以$b$的余数。

正整数$n$的**神奇数制表示**$S(n)$的定义如下：
$$
S(n):=\begin{cases}
c(n),&n\le26\\
S\left(\left\lfloor\frac{n-1}{26}\right\rfloor\right)+c((n-1)\bmod26+1),&n>26
\end{cases}
$$
其中$c(k)$为第$k$个大写英文字母。

编写一个程序，它读取一个正整数$n$的神奇数制表示，输出$\left\lceil\dfrac{n}{26}\right\rceil$的神奇数制表示。

## 输入

一行，一个字符串$S$，即正整数$n$的神奇数制表示。

字符串的长度$|S|$满足$1\le|S|\le5\times10^5$。

## 输出

一行，一个字符串，即$\left\lceil\dfrac{n}{26}\right\rceil$神奇数制表示。

## 样例输入

```plain
BBAA
```

## 样例输出

```plain
BBB
```