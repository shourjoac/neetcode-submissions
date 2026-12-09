class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROW, COL = len(grid), len(grid[0])
        q = collections.deque()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        
        for r in range(ROW):
            for c in range(COL):
                if grid[r][c] == 0:
                    q.append((r,c,0))
        
        while q:
            r,c,dist = q.popleft()
            for dr,dc in directions:
                nr = r+dr
                nc = c+dc
                if (nr>=0 and nc>=0 and nr<ROW and
                    nc<COL and grid[nr][nc] == 2147483647):
                    q.append((nr,nc,dist+1))
                    grid[nr][nc] = dist+1

        