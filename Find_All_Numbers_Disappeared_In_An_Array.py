class Solution(object):
    def findDisappearedNumbers(self, nums):
        l=[]
        s=set(nums)
        length= len(nums)+1
        for i in range(1, length):
            if i not in s:
                l.append(i)
        return l