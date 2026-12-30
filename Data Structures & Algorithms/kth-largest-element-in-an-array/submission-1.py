import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums_heap = nums[:k]
        heapq.heapify(nums_heap)
        for i in range(k, len(nums)):
            if nums[i] > nums_heap[0]:
                heapq.heappop(nums_heap)
                heapq.heappush(nums_heap, nums[i])
        return heapq.heappop(nums_heap)