*1 s, 32 MB*

# 罗马数字

## 描述

一个不大于$9999$的正整数的**罗马数字表示**可通过如下步骤得到：
1. 把这个数拆成整千数、整百数、整十数、一位数之和，且这四种数中每一种至多出现一次；
2. 按从大到小的顺序将拆分成的数转换成罗马数字表示，并拼接起来。
整千数、整百数、整十数、一位数的罗马数字表示如下表所示：


## 输入

输入可能含有以下字符：
- 任何ASCII可见字符（ASCII码为32~126；含空格）；
- 上面的表格中提到的扩展ASCII字符；
- 换行符（ASCII码为10）。

输入的长度不超过$3\times 10^5$。

## 输出

输入的内容ASCII化后的结果。

## 样例输入

```plain
Artículo 1

Todos los seres humanos nacen libres e iguales en dignidad y derechos 
y, dotados como están de razón y conciencia, deben comportarse frat-
-ernalmente los unos con los otros.
```

## 样例输出

```plain
Articulo 1

Todos los seres humanos nacen libres e iguales en dignidad y derechos 
y, dotados como estan de razon y conciencia, deben comportarse frat-
-ernalmente los unos con los otros.
```