class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_map = {}
        for s in strs:
            count = [0] * 26  
            for char in s:
                index = ord(char) - ord('a')
                count[index] += 1 

            key = tuple(count)

            if key in freq_map:
                freq_map[key].append(s)
            else:
                freq_map[key] = [s]

        return list(freq_map.values()) 

                
        