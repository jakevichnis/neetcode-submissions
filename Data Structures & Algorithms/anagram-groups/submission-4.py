from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs):
        output = defaultdict(list)
        for s in strs:
            count = [0] * 26        # our mechanism to get the key for our dictionary key mapping
            for c in s:
                count[ord(c) - ord("a")] += 1       # i actually still have zero idea what this line does, or really why we're using ordinal math to grab what i'm assuming is some form of counter to be passed in as a key
            key = tuple(count)
            output[key].append(s)
        return list(output.values())