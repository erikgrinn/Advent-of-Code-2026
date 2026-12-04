with open("./day_3/input.txt", encoding="utf-8") as file:
    grid = [list(line.strip()) for line in file]


# grid is a list where each item is one row (a list of characters). 
# So len(grid) counts the rows. len(grid[0]) counts the characters—the columns—in the first row.

print(grid[0][0])  # first row, first column
print(len(grid), len(grid[0]))  # rows, columns

# 141 x 141
# brute force: start with smallest square, go through each possible position
# increase size, repeat