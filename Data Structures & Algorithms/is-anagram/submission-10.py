class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        return self.what_letters(s) == self.what_letters(t)

    def what_letters(self, string):
        count = [0] * 26 

        for char in string:
            idx = ord(char) - ord('a')

            count[idx] += 1 

        return count

    