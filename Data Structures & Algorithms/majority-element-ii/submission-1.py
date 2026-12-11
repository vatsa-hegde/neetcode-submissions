class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        result = []
        # tracker = defaultdict(int)
        # for num in nums:
        #     tracker[num] += 1
        #     if tracker[num] > (len(nums) // 3):
        #         result.append(num)
        #         tracker[num] = -50001
        cnt = Counter(nums)

        for num, count in cnt.items():
            if count > len(nums)//3:
                result.append(num)
        return result
        

        