class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        max_length = 0
        num_set = set(nums)
        for num in num_set:
            if (num-1) in num_set:
                continue
            length = 1
            while(num+1) in num_set:
                length+=1
                num+=1
            max_length = max(max_length, length)
        return max_length