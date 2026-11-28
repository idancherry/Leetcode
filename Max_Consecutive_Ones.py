class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        curr=0
        ind=0
        m=0
        while ind<len(nums):
            if nums[ind]==1:
               curr+=1
               if curr>m: m=curr
            else:
                curr=0
                
            ind+=1
            
        return m