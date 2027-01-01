import sys

def solve():
    # 读取输入，去除可能的空白符
    s = sys.stdin.readline().strip()
    
    if not s:
        return

    # 如果长度为1，前缀为空，K=0，K+1=1 -> "A"
    if len(s) == 1:
        print("A")
        return
        
    # 取前缀 P
    p_chars = list(s[:-1])
    
    # 对 P 执行 +1 操作 (Bijective Base-26 increment)
    i = len(p_chars) - 1
    while i >= 0:
        if p_chars[i] == 'Z':
            p_chars[i] = 'A'
            i -= 1
        else:
            # 当前字符不是 Z，直接加 1
            p_chars[i] = chr(ord(p_chars[i]) + 1)
            break
            
    # 如果 i < 0，说明所有位都是 Z，发生了溢出，需要在前面补 A
    if i < 0:
        p_chars.insert(0, 'A')
        
    print(''.join(p_chars))

if __name__ == '__main__':
    solve()
