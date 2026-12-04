class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0 for x in temperatures]
        stacky = [(0, temperatures[0])]
        for i in range(1, len(temperatures)):
            while temperatures[i] > stacky[-1][1] if stacky else None:
                buff = stacky.pop()
                res[buff[0]] = i - buff[0]
                
            stacky.append((i, temperatures[i]))

        return res