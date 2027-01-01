import sys
from math import gcd

def solve():
    # 使用快速输入
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    
    max_p = n * n + n
    
    # 1. 预处理 cnt_pe[P][e]
    # cnt_pe[p][e] 表示有多少对 (c, d) 使得 c*e + d = p
    # P 的范围是 [2, max_p], e 的范围是 [1, n]
    # 初始化二维列表
    cnt_pe = [[0] * (n + 1) for _ in range(max_p + 1)]
    
    for e in range(1, n + 1):
        for c in range(1, n + 1):
            ce = c * e
            # d 从 1 到 n，所以 p 从 ce+1 到 ce+n
            # 直接遍历 d
            for d in range(1, n + 1):
                p = ce + d
                cnt_pe[p][e] += 1
                
    ans = 0
    
    # 2. 枚举既约分数 u/v
    for u in range(1, m + 1):
        for v in range(1, m + 1):
            if gcd(u, v) != 1:
                continue
            
            # 计算该既约分数的权重 W
            max_uv = u if u > v else v
            if max_uv > m:
                continue
            W = m // max_uv
            
            # 3. 枚举倍数 k
            # P = k * u 必须 <= max_p
            k = 1
            while True:
                P = k * u
                if P > max_p:
                    break
                
                total_ways = 0
                
                # 枚举 e
                for e in range(1, n + 1):
                    ways_cd = cnt_pe[P][e]
                    if ways_cd == 0:
                        continue
                    
                    # 枚举 a
                    # 条件: be = k(v - au) > 0  =>  au < v  =>  a < v/u
                    # a >= 1
                    # 最大可能的 a
                    max_a_val = (v - 1) // u
                    if max_a_val > n:
                        max_a_val = n
                    
                    # 如果 max_a_val < 1，则没有合法的 a
                    if max_a_val < 1:
                        continue
                        
                    for a in range(1, max_a_val + 1):
                        rem = k * (v - a * u)
                        # rem 必须能被 e 整除
                        if rem % e != 0:
                            continue
                        b = rem // e
                        if 1 <= b <= n:
                            total_ways += ways_cd
                            
                ans += total_ways * W
                k += 1
                
    print(ans)

if __name__ == '__main__':
    solve()
