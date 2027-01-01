import sys
import bisect

# 设置递归深度，虽然这里不用递归
sys.setrecursionlimit(2000)

def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    iterator = iter(input_data)
    try:
        n = int(next(iterator))
        p = int(next(iterator))
        q = int(next(iterator))
        c = int(next(iterator))
    except StopIteration:
        return

    # 预计算阶乘
    # INF 设为足够大，使得 INF // 2 > max_c
    # max_c <= n! / 2. 
    # 我们只需要比较 c 和 方案数。
    # 如果 方案数 > c，我们就选它。
    # 设 INF = c + 1 是不够的，因为除法。
    # 设 INF = 2 * c + 1
    INF = 2 * c + 1
    
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        val = fact[i-1] * i
        if val > INF:
            fact[i] = INF
        else:
            fact[i] = val
            
    # 可用数字的有序列表
    avail = list(range(1, n + 1))
    
    p_used = False
    q_used = False
    
    ans = []
    
    # 为了快速查找 p 和 q 在 avail 中的位置，我们可以直接扫描，因为 N=1000
    # 或者维护索引。鉴于 N 小，直接 index() 或 scan 是可以接受的，
    # 但为了保险，我们用 bisect 查找值的位置。
    
    for i in range(n):
        re = n - i - 1  # 剩余位置数 (填完当前位后)
        # 当前位填完后，剩余 re 个数。
        # 当前这一步，是从 len(avail) 个数中选 1 个。
        # 令 M = len(avail)。 M = re + 1.
        
        M = len(avail)
        
        # 计算单个分支的基础方案数基数
        # 如果约束已解除 (p_used or (q_used and p_used? No, q_used implies p_used in valid path))
        # 实际上，只要 p_used 为 True，约束就解除了。
        # 如果 p_used 为 False 且 q_used 为 True，这是非法状态，不会进入。
        # 如果 p_used 为 False 且 q_used 为 False，约束活跃。
        
        if p_used:
            # 约束已满足，剩余全排列
            # 选任何一个数，剩余 re 个数的排列数是 fact[re]
            base = fact[re]
            # 所有 M 个数的方案数都是 base
            # 我们要找第 c 个
            # index = (c - 1) // base
            if base == 0:
                # 只剩最后一个数
                idx = 0
            else:
                idx = (c - 1) // base
            x = avail[idx]
            ans.append(x)
            avail.pop(idx)
            # c = c - idx * base
            c -= idx * base
            continue
            
        # 此时 p_used 为 False
        # 如果 q_used 为 True，则非法，不应到达此处。
        # 所以 q_used 也必须为 False (因为如果 q 用了 p 没用，之前就会阻断)
        # 除非... 等等。
        # 如果之前选了 q，而 p 没用，nu=0，c 不会减，也不会选 q。
        # 所以只要程序正常运行到这里，且 p_used=False，那么 q_used 必然 False。
        
        # 状态: p, q 都未用
        # avail 中包含 p 和 q
        # 对于 avail 中的每个数 x:
        # if x == p: nu = fact[re]
        # if x == q: nu = 0
        # if x != p and x != q: nu = fact[re] // 2
        
        # 我们将 avail 分为三类：
        # 1. < p 的非 q 数
        # 2. p
        # 3. > p 的非 q 数
        # 注意 q 可能在 <p 或 >p 中，但其 nu=0，可以忽略或单独处理
        
        # 找出 p 和 q 在 avail 中的索引
        # 由于 avail 是有序的
        idx_p = bisect.bisect_left(avail, p)
        idx_q = bisect.bisect_left(avail, q)
        
        half_base = fact[re] // 2 if re > 0 else 0 # re=0 时 fact[0]=1, 1//2=0? 
        # 当 re=0 时，只剩最后一个数。
        # 如果剩 p，选 p，nu=1 (fact[0]=1).
        # 如果剩 q，选 q，nu=0.
        # 如果剩其他，nu= 1/2? 不，整数除法。
        # 让我们重新审视 re=0 的情况。
        # 如果 re=0，说明这是最后一位。M=1。
        # avail 只有一个数。
        # 如果它是 p: nu=1.
        # 如果它是 q: nu=0.
        # 如果它是 other: nu= fact[0]//2 = 0. 
        # 等等，如果只剩一个数 x (非p非q)，且 p,q 都没用？
        # 不可能，因为 p,q 是两个不同的数。如果只剩 1 个数，p,q 中必有一个已经在前面用了。
        # 但如果 p_used=False，说明 p,q 都没用。那至少剩 2 个数。
        # 所以当 p_used=False 时，re 至少为 1 (因为 M >= 2)。
        # 所以 re >= 1。 fact[re] >= 1.
        
        full_base = fact[re]     # nu for p
        # nu for other = full_base // 2
        
        # 计算累积方案数
        # 遍历 avail 太慢？不，我们可以批量计算。
        
        # 分组：
        # Group A: numbers < p, excluding q
        # Group B: number p
        # Group C: numbers > p, excluding q
        # Note: q contributes 0.
        
        # Count A
        count_A = 0
        # indices 0 to idx_p - 1
        # exclude q if q < p
        if idx_q < idx_p:
            count_A = idx_p - 1
        else:
            count_A = idx_p
            
        nu_A = count_A * (full_base // 2)
        
        if c > nu_A:
            c -= nu_A
            # Check p
            if c <= full_base:
                # Select p
                x = p
                ans.append(x)
                # remove p from avail
                avail.pop(idx_p)
                p_used = True
                continue
            else:
                c -= full_base
                # Check Group C
                # numbers > p, excluding q
                # indices idx_p + 1 to end
                # total items after p: M - idx_p - 1
                # exclude q if q > p
                count_C = M - idx_p - 1
                if idx_q > idx_p:
                    count_C -= 1
                
                nu_C = count_C * (full_base // 2)
                
                if c > nu_C:
                    # This should not happen if c is valid
                    # But maybe q is the last one?
                    # If we skipped all A, p, C, only q remains?
                    # q has nu=0.
                    # So if c is still > 0, it means error or q is left.
                    # If q is left, nu=0, so we can't satisfy c.
                    # But problem guarantees valid c.
                    pass
                
                # We need to find which number in C
                # Each contributes half_base
                half_base_val = full_base // 2
                
                # Index in C: (c - 1) // half_base_val
                idx_in_C = (c - 1) // half_base_val
                
                # Map idx_in_C to actual index in avail
                # C consists of avail[idx_p+1 ... end] minus q
                # Let's iterate through avail from idx_p + 1
                target_idx = idx_p + 1
                current_count = 0
                while target_idx < M:
                    if avail[target_idx] == q:
                        target_idx += 1
                        continue
                    if current_count == idx_in_C:
                        break
                    current_count += 1
                    target_idx += 1
                
                x = avail[target_idx]
                ans.append(x)
                avail.pop(target_idx)
                # c update?
                # c -= idx_in_C * half_base_val
                # But we just selected it.
                # The loop logic for next step will handle remaining c?
                # No, we consumed the blocks before it.
                c -= idx_in_C * half_base_val
                
        else:
            # The answer is in Group A
            # Each contributes half_base
            half_base_val = full_base // 2
            idx_in_A = (c - 1) // half_base_val
            
            # Map idx_in_A to actual index in avail
            # A consists of avail[0 ... idx_p-1] minus q (if q < p)
            target_idx = 0
            current_count = 0
            while target_idx < idx_p:
                if avail[target_idx] == q:
                    target_idx += 1
                    continue
                if current_count == idx_in_A:
                    break
                current_count += 1
                target_idx += 1
            
            x = avail[target_idx]
            ans.append(x)
            avail.pop(target_idx)
            c -= idx_in_A * half_base_val

    sys.stdout.write(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
