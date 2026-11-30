class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0 

        rows, cols = len(grid), len(grid[0])
        islands = 0

        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1":
                    continue
                
                islands += 1
                grid[row][col] = "0"
                stack = [(row, col)]

                while stack:
                    r, c = stack.pop()

                    for nr, nc in (
                        (r - 1, c),
                        (r + 1, c),
                        (r, c-1),
                        (r, c+1)
                    ):

                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == "1"
                        ):

                            grid[nr][nc] = "0"
                            stack.append((nr, nc))
        return islands



        