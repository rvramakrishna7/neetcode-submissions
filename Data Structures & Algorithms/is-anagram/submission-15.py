class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        tracker = {}
        for ch in s:
            tracker[ch] = tracker.get(ch, 0) + 1
        for ch in t:
            tracker[ch] = tracker.get(ch,0) - 1
            if tracker[ch] < 0:
                return False
        return True
