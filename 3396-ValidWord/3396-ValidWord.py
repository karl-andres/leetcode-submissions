# Last updated: 5/10/2026, 4:55:33 PM
class Solution(object):
    def isValid(self, word):
        """
        :type word: str
        :rtype: bool
        """
        vowels = ['a','e','i','o','u']
        wordy = word.lower()
        vowel_counter = 0
        consonant_counter = 0

        if len(wordy) < 3 or not wordy.isalnum():
            return False

        for c in wordy:
            if c in vowels:
                vowel_counter += 1
            elif c not in vowels and not c.isdigit(): 
                consonant_counter += 1
        
        if vowel_counter > 0 and consonant_counter > 0:
            return True
        else:
            return False