class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals = sorted(intervals)
        print(intervals)
        merged_intervals = [intervals[0]]
        idx, merged_idx, max_len = 1, 0, len(intervals)
        def check_overlap(x1,y1,
                          x2,y2):
            '''
            x1 -- x2 -- y1
            x2 -- y1 -- y2
            '''
            return(
                (x1 <= x2 and x2 <= y1) or
                (x2 <= y1 and y1 <= y2)
            )
            pass
        while idx < max_len:
            prev_x,prev_y = merged_intervals[-1]
            next_x,next_y = intervals[idx]
            #print((prev_x,prev_y),'-vs-',(next_x,next_y))
            if check_overlap(prev_x,prev_y,next_x,next_y):
                new_x,new_y = min(prev_x,next_x), max(prev_y,next_y)
                merged_intervals[-1] = [new_x,new_y]
            else:
                new_x,new_y = next_x,next_y
                merged_intervals.append( [new_x,new_y] )
            idx += 1
        return merged_intervals
