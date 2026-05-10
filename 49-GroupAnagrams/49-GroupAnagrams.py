# Last updated: 5/10/2026, 5:00:51 PM
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        ret = defaultdict(list)

        for word in strs:
            count = [0] * 26
            for c in word:
                count[ord(c) - ord('a')] += 1
            #lists can't be keys for dict so make it a tuple
            ret[tuple(count)].append(word)
        return list(ret.values())
