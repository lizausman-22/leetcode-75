class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        row_count = {}

        for row in grid:
            row_tuple = tuple(row)

            if row_tuple in row_count:
                row_count[row_tuple] += 1
            else:
                row_count[row_tuple] = 1

        count = 0

        for j in range(n):
            column = []

            for i in range(n):
                column.append(grid[i][j])

            column_tuple = tuple(column)

            if column_tuple in row_count:
                count += row_count[column_tuple]

        return count