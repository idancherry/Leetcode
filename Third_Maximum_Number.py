class Solution(object):
    def thirdMax(self, nums):
        sol=[None]*3
        for i in nums:
            if sol[2] and i<=sol[2] or i in sol: continue
            if not sol[0] or sol[0]<i:
                sol[2] = sol[1]
                sol[1] = sol[0]
                sol[0] = i
            elif not sol[1] or sol[1]<i:
                sol[2] = sol[1]
                sol[1] = i
            elif not sol[2] or sol[2]<i:
                sol[2] = i
        return sol[0] if sol[2] is None else sol[2]