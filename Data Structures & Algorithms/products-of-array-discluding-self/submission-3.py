class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [1] * len(nums)
        n = len(nums)
        for i in range(1, n, 1):
            ans[i] = ans[i - 1] * nums[i - 1]
        right_prod = 1
        for i in range(n - 1, -1, -1):
            ans[i] *= right_prod
            right_prod *= nums[i]
        return ans
