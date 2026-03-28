class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        islands = 0
        # print (grid)
        rows = len(grid)
        columns = len(grid[0])
        # search = True
        # while search:

        def search( rr, cc):
            if rr < 0 or rr >= rows or cc < 0 or cc >= columns or grid[rr][cc] == "0":
                return
            grid [rr][cc] = "0"
            search(rr + 1, cc)
            search(rr - 1, cc)
            search(rr, cc + 1)
            search(rr, cc - 1)
            return [[rr+1, cc],[rr-1,cc],[rr,cc+1],[rr, cc-1]]
        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == "1":
                    islands += 1

                    nb=search(r,c)
                    print (nb)
        return islands
