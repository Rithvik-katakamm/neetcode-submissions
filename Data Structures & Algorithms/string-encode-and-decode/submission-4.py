class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ''

        for i in strs:
            res += f'{len(i)}#{i}'

        return res

    def decode(self, s: str) -> List[str]:

        res = []
        i = 0 
        j = 0

        while i < len(s):
            j = i 
            while s[j] != '#':
                j += 1 
            len_word = int(s[i:j])

            word = s[j+1: j+1+len_word]
            res.append(word)
            i = j + 1 + len_word

        return res 

