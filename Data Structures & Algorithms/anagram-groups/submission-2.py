class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            w = sorted(word)
            sort = "".join(w)
            if sort in groups:
                groups[sort].append(word)
            else:
                groups[sort] = [word]
        return list(groups.values())
