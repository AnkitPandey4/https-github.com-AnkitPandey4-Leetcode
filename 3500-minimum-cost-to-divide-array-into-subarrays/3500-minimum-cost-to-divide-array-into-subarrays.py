from typing import List

class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        
        prefix_nums = [0] * (n + 1)
        prefix_cost = [0] * (n + 1)
        
        for i in range(n):
            prefix_nums[i + 1] = prefix_nums[i] + nums[i]
            prefix_cost[i + 1] = prefix_cost[i] + cost[i]
            
        dp = [float('inf')] * (n + 1)
        dp[n] = 0
        
        for i in range(n - 1, -1, -1):
            remaining_cost_penalty = k * (prefix_cost[n] - prefix_cost[i])
            for j in range(i, n):
                subarray_cost = prefix_nums[j + 1] * (prefix_cost[j + 1] - prefix_cost[i])
                dp[i] = min(dp[i], subarray_cost + remaining_cost_penalty + dp[j + 1])
                
        return dp[0]
