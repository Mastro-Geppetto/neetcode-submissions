"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        _intervals = [ (i.start,i.end) for i in intervals ]
        _intervals = sorted(_intervals )
        #print(_intervals)
        (start,end) = _intervals[0]
        for (c_start,c_end) in _intervals[1:]:
            if start <= c_start and c_start < end:
                #print(f'{start} <= {c_start} < {end}')
                return False
            (start,end) = (c_start,c_end)
        return True