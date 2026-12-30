class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        # Counts frequency of numbers
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        # Puts frequencies into a heap of tuples
        freqs = []
        for key, value in counts.items():
            heapq.heappush(freqs, ((value, key)))
            if len(freqs) > k:
                heapq.heappop(freqs)

        res = []

        for i in range(k):
            res.append(heapq.heappop(freqs)[1])

        return res