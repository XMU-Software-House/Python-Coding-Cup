import sys

# 增加递归深度限制，虽然本题是迭代解法，但习惯性设置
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

    # 确保 p < q，方便判断相对顺序。 
    # 题目要求 p 在 q 之前。如果输入 p > q，我们交换它们并记住原始意图？
    # 不，题目给定 p, q 是具体的数值。要求是数值 p 出现在数值 q 之前。
    # 我们不需要交换 p, q 的值，只需要在判断时知道哪个是“前驱”，哪个是“后继”。
    # 为了逻辑统一，我们只关心：当前剩余集合里是否包含 p 和 q。
    
    # 预计算阶乘
    fg = [1] * (n + 1)
    for i in range(1, n + 1):
        fg[i] = fg[i - 1] * i
        
    ans = []
    used = [False] * (n + 1)
    
    # has_p: 剩余未填的数字中是否包含 p
    # has_q: 剩余未填的数字中是否包含 q
    # 初始时，所有数字都在剩余集合中
    has_p = True
    has_q = True
    
    # 当前剩余需要填充的位置数，从 n 到 1
    # 在第 i 步（填第 n-i+1 位，或者说还剩 i 个位置要填）
    # 我们遍历候选数字
    
    for remaining_count in range(n, 0, -1):
        # 尝试填入当前位的数字 x，从 1 到 n
        found = False
        for x in range(1, n + 1):
            if used[x]:
                continue
            
            # 计算如果这一位填 x，有多少种合法的后续排列
            # 填完 x 后，剩余位置数 = remaining_count - 1
            next_remaining = remaining_count - 1
            
            # 判断填 x 对 p, q 状态的影响
            new_has_p = has_p and (x != p)
            new_has_q = has_q and (x != q)
            
            count = 0
            if new_has_p and new_has_q:
                # p 和 q 都还在剩余位置中
                # 剩余 next_remaining 个位置，全排列是 next_remaining!
                # 其中一半满足 p 在 q 前，一半满足 q 在 p 前
                count = fg[next_remaining] // 2
            elif new_has_p or new_has_q:
                # 只有一个在剩余位置中，或者都不在（都不在时 next_remaining=0, fg[0]=1）
                # 如果只剩下一个特殊元素，或者没有特殊元素，剩余部分任意排列都合法
                # 因为约束条件 "p before q" 已经由已固定的部分满足（如果其中一个已固定且在另一个之前）
                # 等等，这里需要小心。
                # 情况1: p 已固定，q 还在。只要 p 已经在前面某位，q 在后面任意位置都合法。
                # 情况2: q 已固定，p 还在。如果 q 已经在前面，而 p 还在后面，这违反了 p 在 q 前？
                #       不，题目要求 p 在 q 前。如果 q 已经被填在了当前位置之前，而 p 还没填，
                #       那么无论 p 填在哪里，p 都在 q 的后面。这是非法的！
                #       所以，如果 q 已经被使用（has_q 变为 False），而 p 还没被使用（has_p 为 True），
                #       这种分支下的合法排列数应该是 0。
                
                if not new_has_q and new_has_p:
                    # q 已经填了（在更早的位置），p 还没填。
                    # 这意味着 q 在 p 前面。违反条件。
                    count = 0
                else:
                    # 其他情况：
                    # 1. p 已填，q 没填 (new_has_p=False, new_has_q=True): 合法，p 在前。
                    # 2. p 没填，q 没填 (不可能进这个 elif，因为上面 if 处理了 both true)
                    # 3. p 已填，q 已填 (new_has_p=False, new_has_q=False): 合法。
                    count = fg[next_remaining]
            else:
                # 都不在剩余中，即都填完了。
                count = fg[next_remaining] # 应该是 1 (0!)

            if c > count:
                c -= count
            else:
                # 选定 x
                ans.append(x)
                used[x] = True
                has_p = new_has_p
                has_q = new_has_q
                found = True
                break
        
        if not found:
            # 理论上不会发生，除非 c 超出总合法排列数
            break
            
    print(' '.join(map(str, ans)))

if __name__ == '__main__':
    solve()
