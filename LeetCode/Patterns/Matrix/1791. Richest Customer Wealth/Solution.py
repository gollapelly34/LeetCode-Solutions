class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        wealth = 0
        for row in accounts:
            m = sum(row)
            wealth = max(wealth,m)
        return wealth
  








        """
        max_wealth = 0
        for i in range(len(accounts)):
            wealth = sum(accounts[i])
            if wealth > max_wealth:
                max_wealth = wealth
        return max_wealth
        """
          