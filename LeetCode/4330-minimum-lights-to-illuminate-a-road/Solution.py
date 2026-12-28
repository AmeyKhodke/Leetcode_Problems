class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n+1)
        
        for i in range(n):
            if lights[i] > 0:
                left = max(0,i - lights[i])
                right = min(n-1, i + lights[i])
                
                diff[left] += 1
                diff[right + 1] -= 1

        # Prefix sum
        for i in range(1,n):
            diff[i] += diff[i-1]
        
        # greedy
        count = 0
        i = 0
        while i < n:
            if diff[i] == 0:
                count += 1
                i += 3
            else:
                i += 1
        return count
