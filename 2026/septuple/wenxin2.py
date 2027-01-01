import sys
from math import gcd

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    n = int(input_data[0])
    m = int(input_data[1])
    
    max_p_val = n * n + n
    max_prod = n * n  # 1600 for N=40
    
    # 1. 预处理 cnt_pe[P][e]
    cnt_pe = [[0] * (n + 1) for _ in range(max_p_val + 1)]
    for e in range(1, n + 1):
        for c in range(1, n + 1):
            ce = c * e
            for d in range(1, n + 1):
                p = ce + d
                cnt_pe[p][e] += 1
                
    # 2. 预处理 ways_for_prod[Prod]
    # 对于每个积 Prod，存储所有合法的 e (使得 b=Prod/e 也是 [1,N] 的整数)
    ways_for_prod = [[] for _ in range(max_prod + 1)]
    for b in range(1, n + 1):
        for e in range(1, n + 1):
            prod = b * e
            ways_for_prod[prod].append(e)
            
    ans = 0
    
    # 3. 枚举既约分数 u/v
    for u in range(1, m + 1):
        for v in range(1, m + 1):
            if gcd(u, v) != 1:
                continue
            
            max_uv = u if u > v else v
            if max_uv > m:
                continue
            W = m // max_uv
            
            # 4. 枚举 k
            k = 1
            while True:
                P = k * u
                if P > max_p_val:
                    break
                
                # 枚举 Rem = v - a*u
                # 约束: Prod = k * Rem <= max_prod
                # => Rem <= max_prod // k
                max_rem = max_prod // k
                if max_rem == 0:
                    k += 1
                    continue
                
                # Rem 必须 >= 1
                # 且 a = (v - Rem) / u 必须是 [1, N] 的整数
                # => v - Rem 必须是 u 的倍数
                # => Rem ≡ v (mod u)
                
                # 找到最小的 Rem >= 1 满足 Rem ≡ v (mod u)
                # Rem = v % u ? 
                # v = q*u + r. Rem ≡ r (mod u).
                # 最小正整数 Rem_start:
                rem_mod = v % u
                if rem_mod == 0:
                    rem_start = u
                else:
                    rem_start = rem_mod
                
                if rem_start > max_rem:
                    k += 1
                    continue
                
                total_ways = 0
                # 遍历所有合法的 Rem: rem_start, rem_start + u, ... <= max_rem
                for rem in range(rem_start, max_rem + 1, u):
                    # 计算 a
                    a_val = (v - rem) // u
                    if a_val < 1 or a_val > n:
                        continue
                    
                    prod = k * rem
                    # 遍历该积对应的所有合法 e
                    for e in ways_for_prod[prod]:
                        total_ways += cnt_pe[P][e]
                        
                ans += total_ways * W
                k += 1
                
    print(ans)

if __name__ == '__main__':
    solve()
