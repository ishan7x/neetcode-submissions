from collections import deque
class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        myqueue = deque()
        rows = len(grid)
        columns = len(grid[0])
        for row in range(rows):
            for column in range(columns):
                if grid[row][column] == 0:
                    myqueue.append((column, row)) # adds x,y
        # print(myqueue)

        while myqueue:
            x,y = myqueue.popleft()
            if grid[y][x] == 0:
                curdist = 0
            else:
                curdist = grid[y][x]
            for dx,dy in [(0,1),(0,-1),(1,0),(-1,0)]:
                nx,ny = x+dx, y+dy
                if ((0<=nx<columns) and (0<=ny<rows) and (grid[ny][nx] == 2147483647)):
                    grid[ny][nx] = curdist+1
                    myqueue.append((nx,ny))
        
        return
