class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        prereq = [0] * n

        for u, v in edges:
            prereq[v] |= 1 << u

        total = 1 << n
        dp = [-1] * total
        dp[0] = 0

        for mask in range(total):
            if dp[mask] == -1:
                continue

            pos = bin(mask).count('1') + 1
            remaining = (total - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                remaining ^= bit
                i = bit.bit_length() - 1

                if (mask & prereq[i]) == prereq[i]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[i] * pos

                    if profit > dp[new_mask]:
                        dp[new_mask] = profit

        return dp[total - 1]