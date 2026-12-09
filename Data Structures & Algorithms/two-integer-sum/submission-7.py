class Solution:
    def twoSum(self, nums:List[int], target : int)->List[int]:
        track = {}
        for i,num in enumerate(nums):
            findNum = target - num
            if findNum in track:
                return [track[findNum], i]
            track[num]=i
        return []