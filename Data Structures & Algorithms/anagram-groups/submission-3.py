class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            w = sorted(word)
            j = "".join(w)
            if j in groups:
                groups[j].append(word)
            else:
                groups[j] = [word]

        return list(groups.values())
