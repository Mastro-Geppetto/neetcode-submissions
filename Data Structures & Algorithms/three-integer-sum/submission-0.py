import bisect
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        '''
        1. It will always have -ve to +ve number, as sum = 0
        2. sum_2 = -1 * (left + right number)
        3. if sum_2 is on OR beyond right (ie index =len(arr))
        -4,-1,-1,0,1,2
        -3,-1,-1,0,0,0,1,2,3,4,5,6
        1,2,3,4,5,6,7,8
        '''
        nums = sorted(nums)
        # traverse
        result = set()
        for i in range(len(nums)-2):
            sum_2 = -1*(nums[i])
            # find 2 sum in sub array
            left, right = i+1, len(nums)-1
            while left < right:
                s = nums[left]+nums[right]
                if sum_2 == s:
                    result.add((nums[i],
                                nums[left],
                                nums[right]))
                    left += 1
                elif sum_2 > s:
                    left += 1
                else: #sum_2 < s
                    right -= 1
        return list(result)