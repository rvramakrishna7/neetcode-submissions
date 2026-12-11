class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        n = len(nums)
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            start = i + 1
            end = n - 1
            while start < end:
                curr_sum = nums[i] + nums[start] + nums[end]
                if curr_sum == 0:
                    result.append([nums[i], nums[start], nums[end]])
                    start += 1
                    end -= 1
                    while start < end and nums[start] == nums[start - 1]:
                        start += 1
                elif curr_sum < 0:
                    start += 1
                else:
                    end -= 1
        return result
