# Last updated: 5/10/2026, 4:56:00 PM
class Solution(object):
    def calPoints(self, operations):
        """
        :type operations: List[str]
        :rtype: int
        """
        record = []
        for s in operations:
            if s == '+':
                record.append(record[-1] + record[-2])
            elif s == 'D':
                record.append(2 * record[-1])
            elif s == 'C':
                if record:
                    record.pop(-1)
            else:
                record.append(int(s))
        return sum(record)