class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        memo = set(nums)
        neg = 0
        n = len(nums)
        for i in range(n):
            if nums[i] < 0:
                neg += 1
        
        for i in range(1,n-neg+1):
            if i not in memo:
                return i
        
        return n-neg+1
