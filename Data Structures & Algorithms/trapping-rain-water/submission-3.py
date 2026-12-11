class Solution:
    def trap(self, height: List[int]) -> int:
        max_water = 0
        start = 0
        end = len(height) - 1
        l_max = height[start]
        r_max = height[end]
        while start < end:
            if l_max < r_max:
                start += 1
                l_max = max(l_max, height[start])
                max_water += l_max - height[start]
            else:
                end -= 1
                r_max = max(r_max, height[end])
                max_water += r_max - height[end]
        return max_water
