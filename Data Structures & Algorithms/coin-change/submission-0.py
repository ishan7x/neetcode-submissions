class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        amounts = [float('inf')] * (amount+1)
        # print(amounts)
        amounts[0] = 0
        for i in range(1, amount + 1):
            for coin in coins:
                if ((coin <= i) and (amounts[i - coin] != float('inf'))):
                    amounts[i] = min(amounts[i - coin] + 1, amounts[i])
        return amounts[amount] if amounts[amount] != float('inf') else -1
            
        