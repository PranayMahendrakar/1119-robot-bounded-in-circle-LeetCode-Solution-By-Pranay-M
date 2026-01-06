class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        # Direction vectors: North, East, South, West
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        dir_idx = 0  # Start facing North
        x, y = 0, 0
        
        for c in instructions:
            if c == 'G':
                x += directions[dir_idx][0]
                y += directions[dir_idx][1]
            elif c == 'L':
                dir_idx = (dir_idx - 1) % 4
            else:  # R
                dir_idx = (dir_idx + 1) % 4
        
        # Bounded if: back at origin OR not facing North
        return (x == 0 and y == 0) or dir_idx != 0