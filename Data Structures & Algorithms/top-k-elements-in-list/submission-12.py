class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
         # input
         # nums list of ints, k is the max len of return 

         # code 
         # count the numbets in the list 
        hashy = {}

        for i in nums:
            if i in hashy:
                hashy[i] += 1
            else:
                hashy[i] = 1 

        # sort the numbers in a bucket wrt freq as index 
        buckets = [[] for _ in range(len(nums)+1)]

        for num, freq in hashy.items():
            buckets[freq].append(num)


        #walk it backward and collect nums
        res = []
        for i in range(len(buckets) - 1, 0, -1):
            for number in buckets[i]:
                res.append(number)

                if len(res) == k:
                    return res


