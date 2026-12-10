class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        buckets = [[] for _ in range(len(nums) + 1)]
        result = []
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        for num, count in freq.items():
            buckets[count].append(num)
        for i in range(len(buckets) -1,0, -1):
            for num in buckets[i]:
                result.append(num)
                if len(result) == k:
                    return result
        return []