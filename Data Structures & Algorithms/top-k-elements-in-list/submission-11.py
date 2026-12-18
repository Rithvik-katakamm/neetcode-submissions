class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # input 
        # nums list of ints, k an int,

        # code 
        # define hashmap 
        hashy = {}

        # scan the list, count the numbers => freq map
        for num in nums:
            if num in hashy:
                hashy[num] += 1 
            else:
                hashy[num] = 1

        # run bucket sort
        bucket = [[]]

        # scan the map

        for number, freq in hashy.items():
            bucket[freq].append(number)

         # walk the buckets backward. 
        res = []

        for i in range(len(bucket) - 1, 0, -1):
            if res == k:
                return res
            res.append(bucket[i])
            
            

        


         