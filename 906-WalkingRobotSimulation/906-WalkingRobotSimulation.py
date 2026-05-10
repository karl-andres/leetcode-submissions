# Last updated: 5/10/2026, 4:55:55 PM
class Solution(object):
    def robotSim(self, commands, obstacles):
        """
        :type commands: List[int]
        :type obstacles: List[List[int]]
        :rtype: int
        """
        position = [0, 0]
        directions = ["NORTH", "EAST", "SOUTH", "WEST"]
        pointer = 0
        current = directions[pointer]
        max_distance = 0
        # set of tuples for instant lookup and no duplicates
        obstacles = set(map(tuple,obstacles))
        for command in commands:
            if command == -2:
                if pointer == 0:
                    pointer = 3
                    current = directions[pointer]
                else:
                    pointer -= 1
                    current = directions[pointer]
            elif command == -1:
                if pointer == 3:
                    pointer = 0
                    current = directions[pointer]
                else:
                    pointer += 1
                    current = directions[pointer]
            else:
                for i in range(command):
                    if current == "NORTH":
                        next_pos = [position[0], position[1] + 1]
                    elif current == "EAST":
                        next_pos = [position[0] + 1, position[1]]
                    elif current == "SOUTH":
                        next_pos = [position[0], position[1] - 1]
                    elif current == "WEST":
                        next_pos = [position[0] - 1, position[1]]
                    
                    # use set indexing for instant lookup
                    if tuple(next_pos) in obstacles:
                        break
                    
                    position = next_pos
                    current_distance = (position[0] ** 2) + (position[1] ** 2)
                    if current_distance > max_distance:
                        max_distance = current_distance
        
        return max_distance