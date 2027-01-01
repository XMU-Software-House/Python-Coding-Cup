*1 s, 32 MB*

# 西班牙语

## 描述

西班牙语文本可能出现一些扩展ASCII字符。一些上古时期的电脑不支持扩展ASCII编码，因此西班牙语文本输入到这些电脑之前需要ASCII化，即用ASCII字符来勉强替代这些扩展ASCII字符。

请你写一个程序，按以下替代方案实现西班牙语文本的ASCII化。注意倒问号``¿``或倒叹号应直接删去。

原字符|替代
-----|-----
``Á``|A
``á``|a
``É``|E
``é``|e
``Í``|I
``í``|i
``Ó``|O
``ó``|o
``Ú``|U
``ú``|u
``Ü``|U
``ü``|u
``Ñ``|N
``ñ``|n
``¿``|（删去）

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