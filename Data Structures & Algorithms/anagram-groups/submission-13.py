class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # declare 
        hashy = {}

        # access word
        for word in strs:
            count = [0] * 26 
            for letter in word:
                # mark the letter in the list 
                idx = ord(letter) - ord('a')
                count[idx] += 1 

            # store it
            key = tuple(count)
            if key in hashy:
                hashy[key].append(word)
            else:
                hashy[key] = [word]

        return list(hashy.values())

        