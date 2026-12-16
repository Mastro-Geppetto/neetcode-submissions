class Solution:
    def cmp(self,
            lhs_interval: List[int],
            rhs_interval: List[int])->int:
        '''
        returns
            -1 : lhs_interval < rhs_interval
            0  : lhs_interval <=> rhs_interval == overlap!!
            +1 : lhs_interval > rhs_interval
        '''
        lhs_x, lhs_y = lhs_interval
        rhs_x, rhs_y = rhs_interval
        # 1. less than ?
        if lhs_y < rhs_x:
            return -1
        # 2. greater than
        if rhs_y < lhs_x:
            return 1
        return 0

    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        '''
        1) compare newInterval with each element
        2) if 1, copy current element
        3) if 0, combine with last
        4) if -1, if not inserted til now, do it and rest copy
        '''
        lhs_x,lhs_y = newInterval
        result = []
        for i in range(len(intervals)):
            rhs_x,rhs_y = intervals[i]
            cmp_res = self.cmp((lhs_x,lhs_y),(rhs_x,rhs_y))
            #print((lhs_x,lhs_y), cmp_res, (rhs_x,rhs_y))
            if cmp_res == 1:
                result.append([rhs_x,rhs_y])
            elif cmp_res == 0:
                min_x,max_y = ( min(lhs_x, rhs_x),
                                max(lhs_y, rhs_y) )
                lhs_x,lhs_y = min_x,max_y
            elif cmp_res == -1:
                if lhs_x != -1:
                    result.append([lhs_x, lhs_y])
                    lhs_x = lhs_y = -1
                result.append([rhs_x, rhs_y])
        if lhs_x != -1: # never inserted
            result.append([lhs_x, lhs_y])
        return result