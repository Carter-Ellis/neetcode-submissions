class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        # Counts frequency of numbers
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        # Puts frequencies into list of tuples
        freqs = []
        for key, value in counts.items():
            freqs.append((-value, key))

        # Heapify the freqs list and store k most freq elements in res
        heapq.heapify(freqs)
        res = []

        for i in range(k):
            res.append(heapq.heappop(freqs)[1])

        return res