import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums_heap = [-x for x in nums]
        heapq.heapify(nums_heap)
        for _ in range(k):
            ret = -1 * heapq.heappop(nums_heap)   
        return ret