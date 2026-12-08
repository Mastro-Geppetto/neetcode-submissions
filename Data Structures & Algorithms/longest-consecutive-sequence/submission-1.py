class Solution:
    def fill(self, flood, num):
        if flood[num] != num:
            flood[num] = self.fill(flood, flood[num])
        return flood[num]
    def longestConsecutive(self, nums: List[int]) -> int:
        flood = {}
        for n in nums:
            flood[n] = n
            if n-1 in flood:
                flood[n] = self.fill(flood, n-1)
            if n+1 in flood:
                flood[n+1] = flood[n]
        # make all islands point to smallest number
        # ~O(n) ?
        for n in flood.keys():
            self.fill(flood, n)
        # find unique value count
        counter = {}
        largest_count_till_now = 0
        for v in flood.values():
            if v not in counter:
                counter[v] = 1
            else:
                counter[v] += 1
            largest_count_till_now = max(largest_count_till_now, counter[v])
        #print(counter)
        return largest_count_till_now