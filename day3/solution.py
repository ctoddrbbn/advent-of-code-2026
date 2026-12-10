
grid = [list(line.strip()) for line in open('input.txt')]

squares = 0
for r in range(len(grid)):
    for c in range(len(grid[r])):
        if grid[r][c] == '#':
            # for i in range(c + 1, len(grid[r])):
            #     if grid[r][i] == '#':
            #         if r + i - c < len(grid) and grid[r + i - c][c] == '#' and grid[r + i - c][i] == '#':
            #             squares += 1

            for i in range(0, len(grid) - r):
                for j in range(1, len(grid[r]) - c):
                    # print(r + i, c + j, i, j)
                    if r + j + i < len(grid) and c + j < len(grid) and 0 <= c - i and 0 <= c + j - i < len(grid) \
                        and grid[r + i][c + j] == '#' and grid[r + j][c - i] == '#' and grid[r + j + i][c + j - i] == '#':
                        squares += 1
                        # print(r, c, i, j)

print(squares)
