import operator
from itertools import accumulate

class Solver:
    def __init__(self, n, p, q, c):
        self.n, self.p, self.q, self.c = n, p, q, c
        self.__fac = list(accumulate(range(1, n + 1), operator.mul, initial=1))

    def __solve(self, nums, c, constr):
        ans = []
        for n in range(len(nums), 0, -1):
            def update_params(x, delta, constr_new):
                nonlocal ans, nums, c, constr
                ans.append(nums[x])
                nums.pop(x)
                c -= delta
                constr = constr_new
            if constr is None:
                if n == 1:
                    ans.append(nums[0])
                    break
                x = c // self.__fac[n - 1]
                update_params(x, x * self.__fac[n - 1], constr)
            else:
                if n == 2:
                    ans.append(nums[constr[0]])
                    ans.append(nums[constr[1]])
                    break
                block = self.__fac[n - 1] >> 1
                x = c // block
                if constr[0] < constr[1]:
                    if x < constr[0]:
                        update_params(x, x * block, (constr[0] - 1, constr[1] - 1))
                    elif x <= constr[0] + 1:
                        update_params(constr[0], constr[0] * block, None)
                    elif x <= constr[1]:
                        update_params(x-1, x * block, (constr[0], constr[1] - 1))
                    else:
                        update_params(x, x * block, constr)
                else:
                    if x < constr[1]:
                        update_params(x, x * block, (constr[0] - 1, constr[1] - 1))
                    elif x < constr[0] - 1:
                        update_params(x+1, x * block, (constr[0] - 1, constr[1]))
                    elif x <= constr[0]:
                        update_params(constr[0], (constr[0]-1) * block, None)
                    else:
                        update_params(x, x * block, constr)
        return ans

    def solve(self):
        return self.__solve(list(range(1, n + 1)), c - 1, (p - 1, q - 1))

n = 7
fact = 5040
with open('prog1_out.txt', 'w') as fout:
    for p in range(1, n + 1):
        for q in range(1, n + 1):
            if q != p:
                for c in range(1, fact//2 + 1):
                    for x in Solver(n, p, q, c).solve():
                        fout.write(f'{x} ')
                    fout.write('\n')