class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        mins = 0
        m = len(grid)
        n = len(grid[0])
        q = deque([])
        fresh = 0
        def bfs(i, j, mat, q):
            nonlocal fresh
            if (i+1) < m and j < n:
                if mat[i+1][j] == 1:
                    mat[i+1][j] = 2
                    q.append((i+1,j))
                    fresh -= 1
                     
            if i < m and (j+1) < n:
                if mat[i][j+1] == 1:
                    mat[i][j+1] = 2
                    q.append((i,j+1))
                    fresh -= 1

            if (i-1) >= 0 and j < n:
                if mat[i-1][j] == 1:
                    mat[i-1][j] = 2
                    q.append((i-1,j))
                    fresh -= 1

            if i < m and (j-1) >= 0:
                if mat[i][j-1] == 1:
                    mat[i][j-1] = 2
                    q.append((i,j-1))
                    fresh -= 1

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i,j))
                elif grid[i][j] == 1:
                    fresh += 1

        q.append((-1,-1))
        while len(q) > 1:
            i,j = q.popleft()
            if i == j == -1:
                q.append((-1,-1))
                mins += 1
                continue
            bfs(i, j, grid, q)

    
        if fresh > 0:
            return -1
        return mins

        

        