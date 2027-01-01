import operator, sys
from itertools import accumulate

sys.setrecursionlimit(2000)

class Solver:
    def __init__(self, n, p, q, c):
        self.n, self.p, self.q, self.c = n, p, q, c
        self.__fac = list(accumulate(range(1, n + 1), operator.mul, initial=1))

    def __solve(self, nums, c, constr=None):
        n = len(nums)
        if constr is None:
            if n == 1:
                return nums
            x = c // self.__fac[n - 1]
            return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*self.__fac[n - 1])
        else:
            if n == 2:
                return [nums[constr[0]], nums[constr[1]]]
            block = self.__fac[n - 1] >> 1
            x = c // block
            if constr[0] < constr[1]:
                if x < constr[0]:
                    return [nums[x]] + self.__solve(
                        nums[:x] + nums[x+1:], c - x*block, (constr[0] - 1, constr[1] - 1)
                    )
                elif x <= constr[0] + 1:
                    return [nums[constr[0]]] + self.__solve(
                        nums[:constr[0]] + nums[constr[0]+1:], c - constr[0]*block
                    )
                elif x <= constr[1]:
                    return [nums[x-1]] + self.__solve(
                        nums[:x-1] + nums[x:], c - x*block, (constr[0], constr[1] - 1)
                    )
                else:
                    return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*block, constr)
            else:
                if x < constr[1]:
                    return [nums[x]] + self.__solve(
                        nums[:x] + nums[x+1:], c - x*block, (constr[0] - 1, constr[1] - 1)
                    )
                elif x < constr[0] - 1:
                    return [nums[x+1]] + self.__solve(
                        nums[:x+1] + nums[x+2:], c - x*block, (constr[0] - 1, constr[1])
                    )
                elif x <= constr[0]:
                    return [nums[constr[0]]] + self.__solve(
                        nums[:constr[0]] + nums[constr[0]+1:], c - (constr[0]-1)*block
                    )
                else:
                    return [nums[x]] + self.__solve(nums[:x] + nums[x+1:], c - x*block, constr)

    def solve(self):
        return self.__solve(list(range(1, self.n + 1)), self.c - 1, (self.p - 1, self.q - 1))

n, p, q, c = map(int, input().split())
print(' '.join(map(str, Solver(n, p, q, c).solve())))