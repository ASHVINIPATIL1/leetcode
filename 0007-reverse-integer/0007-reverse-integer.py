class Solution:
    def reverse(self, x: int) -> int:
        x = str(x)
        sign = 0

        if x[0] == '-':
            sign = -1
            x = x[1:]
        else:
            sign = 1

        result = x[::-1]

        limit = str(2**31) if sign == -1 else str(2**31 - 1)

        if len(result) > len(limit):
            return 0

        if len(result) == len(limit) and result > limit:
            return 0

        return sign * int(result)

        