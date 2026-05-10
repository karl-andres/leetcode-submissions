# Last updated: 5/10/2026, 4:55:32 PM
class Solution:
    def queryResults(self, limit: int, queries: List[List[int]]) -> List[int]:
        ball_to_color = {}
        color_count = defaultdict(int)
        distinct = 0
        res = []

        for ball, new_color in queries:
            if ball in ball_to_color:
                old_color = ball_to_color[ball]
                color_count[old_color] -= 1
                if color_count[old_color] == 0:
                    distinct -= 1
            ball_to_color[ball] = new_color
            if color_count[new_color] == 0:
                distinct += 1
            color_count[new_color] += 1
            res.append(distinct)

        return res