# Last updated: 5/10/2026, 4:55:54 PM
class Solution(object):
    def spellchecker(self, wordlist, queries):
        """
        :type wordlist: List[str]
        :type queries: List[str]
        :rtype: List[str]
        """
        def mask(word):
            masked = ''.join('*' if c.lower() in 'aeiou' else c for c in word.lower())
            return masked

        exact = set(wordlist)
        capitals = {word.lower() : word for word in wordlist[::-1]}
        vowels = {mask(word): word for word in wordlist[::-1]}

        res = [] 
        for query in queries:
            if query in exact:
                res.append(query)
                continue
            if query.lower() in capitals:
                res.append(capitals[query.lower()])
                continue
            if mask(query) in vowels:
                res.append(vowels[mask(query)])
            else:
                res.append("")
        
        return res