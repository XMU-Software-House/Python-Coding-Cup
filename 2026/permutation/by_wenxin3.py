import sys

def solve():
    # 快速输入
    input_data = sys.stdin.buffer.read().split()
    if not input_data:
        return
    
    it = iter(input_data)
    try:
        n = int(next(it))
        p = int(next(it))
        q = int(next(it))
        c = int(next(it))
    except StopIteration:
        return

    # 预计算阶乘
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i
        
    used = [False] * (n + 1)
    ans = []
    has_p = True
    has_q = True
    
    for i in range(n):
        m = n - i  # 剩余数字个数
        if m == 0:
            break
            
        # 遍历所有可能的数字 x，从小到大
        for x in range(1, n + 1):
            if used[x]:
                continue
            
            # 计算如果选 x，后续有多少合法排列
            next_has_p = has_p and (x != p)
            next_has_q = has_q and (x != q)
            
            cnt = 0
            if next_has_p and next_has_q:
                # p, q 都还在后面
                cnt = fact[m - 1] // 2
            elif not next_has_p and next_has_q:
                # p 已定(在前面或当前), q 还在后面 -> 合法
                cnt = fact[m - 1]
            elif next_has_p and not next_has_q:
                # q 已定(在前面或当前), p 还在后面 -> 非法 (p必须在q前)
                cnt = 0
            else: # not next_has_p and not next_has_q
                # 都定好了
                cnt = fact[m - 1]
            
            if c > cnt:
                c -= cnt
            else:
                # 选中 x
                ans.append(x)
                used[x] = True
                if x == p:
                    has_p = False
                if x == q:
                    has_q = False
                break # 选中后跳出内层循环，处理下一位
                
    sys.stdout.write(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
