class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        memory = defaultdict(int)
        mejority = len(nums) // 2

        for num in nums:
            memory[num] += 1
            if memory[num] > mejority:
                return num
        return 0

        