class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        # Counts frequency of numbers
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        # Puts nums into buckets of frequencies
        buckets = [[] for i in range(len(nums))]

        for num, freq in counts.items():
            print(num)
            buckets[freq - 1].append(num)

        res = []

        currFreq = len(nums) - 1
        
        while currFreq >= 0:
            bucket = buckets[currFreq]
            for num in bucket:
                res.append(num)
                k -= 1
                if k <= 0:
                    return res
            currFreq -= 1


        return res