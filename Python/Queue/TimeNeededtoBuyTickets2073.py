class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
            ans = 0
            i = 0
            while tickets[k] != 0:
                if i == len(tickets):
                    i = 0
                if tickets[i] != 0:
                    tickets[i] -= 1
                    ans += 1
                i += 1
            return ans

#Better one pass solution
class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        ans = 0
        for i in range(len(tickets)):
            if i <= k:
                ans += min(tickets[k], tickets[i])
            else:
                ans += min(tickets[k] - 1, tickets[i])
        return ans
