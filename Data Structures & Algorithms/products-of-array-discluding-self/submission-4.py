class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        if n < 2:
            return nums
        if n == 2:
            return nums[::-1]
        pre = [1]*n
        post = [1]*n
        pre[0], post[n-1] = nums[0], nums[n-1]
        
        for i in range(1,len(nums)):
            pre[i] = nums[i]*pre[i-1]
        
        for j in range(n-2,-1,-1):
            post[j] = nums[j] * post[j+1]
        
        result = [1]*n
        result[0], result[n-1] = post[1], pre[n-2]
        for k in range(1,n-1):
            result[k] = pre[k-1] * post[k+1]
        
        return result

