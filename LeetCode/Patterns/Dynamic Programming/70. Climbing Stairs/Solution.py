class Solution:
    def climbStairs(self, n,: int, dp) -> int:
        dp = [-1]*(n+1)
        return self.calculate(n,dp)
        def calculate(self,n,dp):
            if n < 0:
                return 0
            if dp[n] != -1:
                return dp[n]
            if n==0:
                return 1
            dp[n] =  self.climbStairs(n-1) +self.climbStairs(n-2) 
            return dp[n]










        """
        dp = [-1]*(n+1)
        if n==0 or n==1:
            return 1
        dp[0] = 1
        dp[1] = 1
        for i in range (2,n+1):
            dp[i] = dp[i-1] + dp[i-2]
        return dp[n]


         dp = [-1]*(n+1)
         def solve(n):
            if n==0 or n==1:
               return 1
            if dp[n] != dp[n]:
                return dp[n]
            dp[n] = solve(n-1) 



        """
        