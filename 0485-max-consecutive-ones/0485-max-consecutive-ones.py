class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count=0
        maxone=0
        n=len(nums)
        for i in range(n):
            if nums[i]==1:
                count+=1
            else:
                maxone=max(count,maxone)
                count=0
        return max(maxone,count)
        
        