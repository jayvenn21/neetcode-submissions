class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        pairs = defaultdict(list)
        for st in strs:
            key = [0] * 26
            for c in st:
                key[ord(c) - ord('a')] += 1
            pairs[tuple(key)].append(st)
        return [val for key, val in pairs.items()]
                
        