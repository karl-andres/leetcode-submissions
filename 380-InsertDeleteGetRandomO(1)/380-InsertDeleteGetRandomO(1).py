# Last updated: 6/8/2026, 10:12:57 PM
1import random
2
3class RandomizedSet:
4
5    def __init__(self):
6        self.map = {}
7        self.list = []
8
9    def insert(self, val: int) -> bool:
10        if val in self.map:
11            return False
12        self.list.append(val)
13        self.map[val] = len(self.list) - 1
14        return True
15
16    def remove(self, val: int) -> bool:
17        if val not in self.map:
18            return False
19        index = self.map[val]
20        # swap and pop and update map
21        self.map[self.list[-1]] = index
22        self.list[index], self.list[-1] = self.list[-1], self.list[index]
23        self.list.pop()
24        self.map.pop(val, None)
25        return True
26    def getRandom(self) -> int:
27        return random.choice(self.list)
28
29
30# Your RandomizedSet object will be instantiated and called as such:
31# obj = RandomizedSet()
32# param_1 = obj.insert(val)
33# param_2 = obj.remove(val)
34# param_3 = obj.getRandom()