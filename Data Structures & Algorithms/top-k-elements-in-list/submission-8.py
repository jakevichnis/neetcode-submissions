from collections import Counter
class Solution:
    def topKFrequent(self, nums, k):
        counter = Counter(nums)
        buckets = [0] * (len(nums) + 1)
        for num, freq in counter.items():
            if buckets[freq] == 0:
                buckets[freq] = [num]
            else:
                buckets[freq].append(num)
        ret = []
        for i in range(len(nums), -1, -1):
            if buckets[i] != 0:
                ret.extend(buckets[i])
            if len(ret) == k:
                break
        return ret