def main(file):
    grid = [[c == "#" for c in line.strip()] for line in file.readlines()]
    num_squares = 0
    for row_n in range(len(grid)):
        for col_n in range(len(grid[row_n]) - 1):
            if not get_safe(grid, row_n, col_n):
                continue
            for width in range(1, len(grid[row_n]) - col_n):
                if get_safe(grid, row_n, col_n + width) and get_safe(grid, row_n + width, col_n) and get_safe(grid, row_n + width, col_n + width):
                    num_squares += 1
    print(num_squares)



def get_safe(grid, row, col):
    if row >= len(grid) or row < 0:
        return False
    if col >= len(grid[row]) or col < 0:
        return False
    return grid[row][col]

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)