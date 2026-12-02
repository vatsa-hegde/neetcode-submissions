class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        heap = []
        count = Counter(nums)

        for key,v in count.items():
            heapq.heappush(heap,(-v,key))
        
        result = []
        while heap and k > 0:
            # print(k,heap)
            result.append(heapq.heappop(heap)[1])
            k-=1

        return result

        
