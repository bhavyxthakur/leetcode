class Solution:
    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
        if sum(gas) < sum(cost):
            return -1

        start = 0
        balance = 0

        for i in range(len(gas)):
            if balance < 0:
                start = i
                balance = 0
                
            balance += (gas[i] - cost[i])

        return start
        