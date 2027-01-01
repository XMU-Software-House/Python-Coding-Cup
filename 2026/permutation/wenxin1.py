import sys

# 增加递归深度，虽然本题是迭代，但以防万一
sys.setrecursionlimit(2000)

def solve():
    # 读取输入
    try:
        line = sys.stdin.readline()
        if not line:
            return
        n, p, q, c = map(int, line.split())
    except ValueError:
        return

    # 定义一个足够大的数，代表“无穷大”或“超过c的值”
    # 只要比 c 大即可，为了方便除法，我们设 INF = c + 1 是不够的，
    # 因为后面有除以2的操作。
    # 策略：如果真实阶乘 > 2*c，我们就认为它“足够大”，记为 INF。
    # 这样 INF // 2 仍然 >= c (如果 INF = 2*c + 1, 则 //2 = c)。
    # 为了安全，我们设 INF = 2 * c + 100
    
    INF = 2 * c + 100
    
    # 预计算阶乘
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        val = fact[i-1] * i
        if val > INF:
            fact[i] = INF
        else:
            fact[i] = val
            
    # available 数组标记数字是否可用
    available = [True] * (n + 1)
    ans = []
    
    # 当前剩余的数字个数
    # 初始时，所有 n 个数字都可用
    
    for i in range(n):
        re = n - i - 1  # 填完当前位后，剩余的位置数
        
        # 枚举当前位可以填的数字 x (从 1 到 n)
        for x in range(1, n + 1):
            if not available[x]:
                continue
            
            # 计算如果当前位填 x，剩下的 re 个位置有多少种合法排列
            # 约束：p 必须在 q 前面
            
            if x == q:
                # 如果当前填了 q，而 p 还没填（因为 p!=q，且 p 还在剩余集合里或者已经填了？）
                # 注意：如果 p 已经填过了（即在 ans 中），那么 q 出现在 p 后面是合法的。
                # 但是，我们的逻辑是“逐位确定”。
                # 如果 p 已经在 ans 中，说明 p 在当前位置之前，那么 q 现在放是合法的。
                # 如果 p 还没放（available[p] is True），那么 q 放在 p 前面，非法。
                
                # 检查 p 是否已经使用
                if not available[p]:
                    # p 已经出现在前面了，所以 q 现在放是合法的
                    # 剩余 re 个位置，任意排列都合法（因为 p 已在 q 前）
                    nu = fact[re]
                else:
                    # p 还没出现，q 先出现了，非法
                    nu = 0
                    
            elif x == p:
                # 当前填 p
                # 剩余 re 个位置，q 必须在这些位置中出现（如果 q 还没放）
                # 或者 q 已经放了？不可能，因为如果 q 放了，x==q 分支会处理。
                # 所以 q 一定在剩余位置中。
                # 约束变为：在剩余 re 个位置中，q 可以在任意位置，因为 p 已经在 q 前面了。
                # 所以剩余 re 个数的全排列都合法。
                nu = fact[re]
                
            else:
                # x 既不是 p 也不是 q
                # p 和 q 都在剩余位置中（或者其中一个已用？不，如果其中一个已用，逻辑不同）
                
                # 情况 A: p 和 q 都还没用 (available[p] and available[q])
                # 此时剩余 re 个位置中包含 p 和 q。
                # 合法排列数 = 剩余全排列 / 2
                if available[p] and available[q]:
                    # fact[re] 可能是 INF
                    if fact[re] >= INF:
                        nu = INF # 足够大
                    else:
                        nu = fact[re] // 2
                
                # 情况 B: p 已用，q 没用 (not available[p] and available[q])
                # p 在前面，q 在后面，合法。剩余任意排。
                elif not available[p] and available[q]:
                    nu = fact[re]
                    
                # 情况 C: p 没用，q 已用 (available[p] and not available[q])
                # q 在前面，p 在后面，非法！
                # 等等，如果 q 已经用了，说明 q 在当前位置之前。
                # 现在放 x (非p非q)，p 还在后面。
                # 那么顺序是 q ... x ... p。 q 在 p 前面，非法。
                elif available[p] and not available[q]:
                    nu = 0
                    
                # 情况 D: p 和 q 都已用
                # 约束已满足，剩余任意排。
                else: # not available[p] and not available[q]
                    nu = fact[re]

            # 决策
            if nu == 0:
                continue
            
            # 如果 nu >= c，说明第 c 个排列就在以 x 开头的这些排列中
            # 注意：如果 nu 是 INF，它肯定 >= c
            if c <= nu:
                ans.append(x)
                available[x] = False
                break
            else:
                # 否则，跳过这 nu 个排列
                c -= nu
                
    print(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
