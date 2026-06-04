# Last updated: 6/4/2026, 7:29:49 PM
1"""
2
3"""
4
5class Solution:
6    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
7        # BRUTE FORCE MUTHAFUKA (Calculate all possibilites and choose minimum)
8        plans = []
9
10        # calculate all possibilites when starting with land
11        for i in range(len(landStartTime)):
12            landEndTime = landStartTime[i] + landDuration[i]
13            for j in range(len(waterStartTime)):
14                if landEndTime < waterStartTime[j]:
15                    totalEndTime = waterStartTime[j] + waterDuration[j]
16                    plans.append(totalEndTime)
17                else:
18                    totalEndTime = landEndTime + waterDuration[j]
19                    plans.append(totalEndTime)
20
21        # calculate all possibilites when starting with water
22        for i in range(len(waterStartTime)):
23            waterEndTime = waterStartTime[i] + waterDuration[i]
24            for j in range(len(landStartTime)):
25                if waterEndTime < landStartTime[j]:
26                    totalEndTime = landStartTime[j] + landDuration[j]
27                    plans.append(totalEndTime)
28                else:
29                    totalEndTime = waterEndTime + landDuration[j]
30                    plans.append(totalEndTime)
31        print(plans)        
32        return min(plans)