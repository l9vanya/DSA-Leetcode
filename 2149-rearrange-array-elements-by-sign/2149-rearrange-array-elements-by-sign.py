class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        n=len(nums)
        new=[0]*n
        j=0
        k=1
        for i in range(n):
            if nums[i]>=0:
                new[j]=nums[i]
                j+=2
            else:
                new[k]=nums[i]
                k+=2
        return new
        
