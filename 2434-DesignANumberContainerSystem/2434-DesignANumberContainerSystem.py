# Last updated: 5/10/2026, 4:55:38 PM
class NumberContainers(object):

    def __init__(self):
        self.numbersToIndices = {}
        self.indexToNumbers = {}

    def change(self, index, number):
        """
        :type index: int
        :type number: int
        :rtype: None
        """
        if index in self.numbersToIndices:
            previousNum = self.numbersToIndices[index]
            if previousNum in self.indexToNumbers:
                self.indexToNumbers[previousNum].remove(index)
                if self.indexToNumbers[previousNum] == []:
                    del self.indexToNumbers[previousNum]

        self.numbersToIndices[index] = number

        if number in self.indexToNumbers:
            self.indexToNumbers[number].add(index)
        else:
            self.indexToNumbers[number] = SortedSet()
            self.indexToNumbers[number].add(index)

    def find(self, number):
        """
        :type number: int
        :rtype: int
        """
        if number in self.indexToNumbers and self.indexToNumbers[number]:
            output = self.indexToNumbers[number][0]
            return output
        else:
            return -1

# Your NumberContainers object will be instantiated and called as such:
# obj = NumberContainers()
# obj.change(index,number)
# param_2 = obj.find(number)