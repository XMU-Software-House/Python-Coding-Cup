import sys

# 设置递归深度，虽主要用迭代
sys.setrecursionlimit(2000)

def solve():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    p = int(next(it))
    q = int(next(it))
    c = int(next(it))

    # 预计算阶乘
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i
        
    used = [False] * (n + 1)
    ans = [0] * n  # 预分配列表，比 append 稍快或相当
    ans_idx = 0
    
    has_p = True
    has_q = True
    
    # 缓存常用值
    p_val = p
    q_val = q
    
    for i in range(n):
        m = n - i
        base = fact[m - 1]
        half_base = base >> 1  # base // 2, 位运算稍快
        
        selected = -1
        
        # 内层循环：遍历所有可能的数字
        # 优化：使用 while 循环或局部变量加速访问
        for x in range(1, n + 1):
            if used[x]:
                continue
            
            # 快速判断贡献
            # 状态组合:
            # 1. has_p, has_q
            # 2. !has_p, has_q
            # 3. has_p, !has_q
            # 4. !has_p, !has_q
            
            if has_p and has_q:
                if x == p_val:
                    cnt = base
                elif x == q_val:
                    cnt = 0
                else:
                    cnt = half_base
            elif not has_p and has_q:
                # p already placed, q remaining
                # Any placement is valid as long as we don't place q before p? 
                # No, p is already placed BEFORE current position. So q will be after p. Valid.
                cnt = base
            elif has_p and not has_q:
                # q already placed, p remaining
                # q is BEFORE current position. p will be AFTER. Invalid.
                cnt = 0
            else:
                # Both placed
                cnt = base
                
            if c > cnt:
                c -= cnt
            else:
                selected = x
                break
        
        if selected == -1:
            # Should not happen if c is valid
            break
            
        ans[ans_idx] = selected
        ans_idx += 1
        used[selected] = True
        
        if selected == p_val:
            has_p = False
        elif selected == q_val:
            has_q = False
            
    sys.stdout.write(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
