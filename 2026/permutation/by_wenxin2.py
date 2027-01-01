import sys

# 设置递归深度，虽然本题主要使用迭代
sys.setrecursionlimit(2000)

def solve():
    # 使用 buffer 读取以加速输入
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

    # 1. 预计算阶乘 fact[i] = i!
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i
        
    # 2. 初始化状态
    used = [False] * (n + 1)
    ans = []
    has_p = True
    has_q = True
    
    # 3. 逐位确定
    for i in range(n):
        m = n - i  # 当前剩余数字个数
        
        # 遍历所有可能的数字 x (从小到大)
        for x in range(1, n + 1):
            if used[x]:
                continue
            
            # 计算如果当前位选 x，剩余部分的合法排列数
            cnt = 0
            
            # 临时判断选 x 后的状态
            next_has_p = has_p and (x != p)
            next_has_q = has_q and (x != q)
            
            if next_has_p and next_has_q:
                # p, q 都还在剩余中
                # 剩余 m-1 个位置，全排列的一半合法
                cnt = fact[m - 1] // 2
            elif not next_has_p and next_has_q:
                # p 已用(或在当前位被消耗), q 还在
                # p 在前面，q 在后面，合法
                cnt = fact[m - 1]
            elif next_has_p and not next_has_q:
                # p 还在, q 已用(或在当前位被消耗)
                # q 在前面，p 在后面 -> 非法
                cnt = 0
            else: # not next_has_p and not next_has_q
                # p, q 都用了
                cnt = fact[m - 1]
                
            if c > cnt:
                c -= cnt
            else:
                # 选定 x
                ans.append(x)
                used[x] = True
                if x == p:
                    has_p = False
                if x == q:
                    has_q = False
                break # 跳出内层循环，处理下一位
                
    sys.stdout.write(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
