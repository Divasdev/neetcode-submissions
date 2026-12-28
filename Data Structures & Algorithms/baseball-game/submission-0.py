class Solution:
    def calPoints(self, operations: list[str]) -> int:
        record = []



        for x in operations:
            
            if x =="+":
                record.append(record[-1]+record[-2])
            elif x=="C":
                record.pop()

            elif x=="D":
                record.append(2*record[-1])

            else:
                record.append(int(x))
        return sum(record)




