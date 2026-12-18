class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        dirs = [[1, 0], [-1, 0], [0,1],[0,-1]]
        ROWS, COLS = len(grid), len(grid[0])
        mins = 0
        fresh = 0

        q = collections.deque()

        # def bfs(r, c):
        #     q.append(grid[r][c])

        #     while q:
        #         r, c = q.popleft()
        #         for dr, dc in dirs:
        #             nr, nc = r + dr, c + dc
        #             if (nr < 0 or nc < 0 or nr > ROWS or nc > COLS or grid[nr][nc] == '0'):
        #                 continue
        #             if grid[nr][nc] == '1':

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    q.append((r, c))
                    # bfs(r, c)
        
        while fresh > 0 and q:
            length = len(q)
            for i in range(length):
                r, c = q.popleft()
                for dr, dc in dirs:
                    row, col = r + dr, c + dc
                    if (row in range(ROWS) and col in range(COLS) and grid[row][col] == 1):
                        grid[row][col] = 2
                        q.append((row, col))
                        fresh -= 1
            mins += 1

        return mins if fresh == 0 else -1