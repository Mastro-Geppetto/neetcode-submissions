import math
class Solution:
    def countBits(self, n: int) -> List[int]:
        # count num of ones
        '''
        0000    0       0
        0001    1       1
        0010    1       2
        0011    1+1     3
        0100    1       4
        0101    1+1     5
        0110    1+1     6
        0111    1+1+1   7
        1000    1       8
        1001    1+1     9
        1010    1+1     10
        1011    1+1+1   11
        1100    1+1     12
        1101    1+1+1   13
        1110    1+1+1   14
        1111    1+1+1+1 15
        '''
        # pow of 2 have only one 1
        result = [0]*(n+1)
        pow_2, next_pow_2 = 0,1
        for i in range(1,n+1):
            if i == next_pow_2:
                pow_2 = next_pow_2
                next_pow_2 = next_pow_2 << 1
                result[i] = 1
            else:
                result[i] = 1 + result[i-pow_2]
            print(i, result[i], pow_2)
        return result