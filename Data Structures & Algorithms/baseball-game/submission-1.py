class Solution:
    def calPoints(self, operations: List[str]) -> int:
        output = []
        for i in range(len(operations)):
            if operations[i] == 'D':
                output.append(int(output[-1]*2))
            elif operations[i] == "+":
                output.append(int(output[i-1]+output[i-2]))
            elif operations[i] == 'C':
                output.pop()
            else:
                output.append(int(operations[i]))
        return sum(output)  


            