class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n,m = len(grid), len(grid[0])
        result = 0
        def dfs(i,j):
            nonlocal grid
            # print(i,j)
            if i >= n or i < 0 or j >= m or j < 0 or grid[i][j] == "0":
                return
            # print(grid[i][j], grid[i][j] == 0, "in")
            grid[i][j] = "0" 
            for x,y in [(-1,0), (1,0), (0,-1), (0,1)]:
                dfs(i+x, j+y)
        
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    result += 1
                    dfs(i,j)
        return result

        


            
        