def main(file):
    grid = [[c == "#" for c in line.strip()] for line in file.readlines()]
    num_squares = 0
    for row_n in range(len(grid)):
        for col_n in range(len(grid[row_n]) - 1):
            if not get_safe(grid, row_n, col_n):
                continue
            num_squares += count_squares(grid, row_n, col_n)
    print(num_squares)

def count_squares(grid, y_initial, x_initial):
    count = 0
    for y in range(y_initial, len(grid)):
        for x in range(x_initial + 1, len(grid[0])):
            if not get_safe(grid, y, x):
                continue
            vector = (x - x_initial, y - y_initial)
            vector_90 = (-vector[1], vector[0])
            vector_180 = (-vector_90[1], vector_90[0])

            if get_safe(grid, y + vector_90[1], x + vector_90[0]) and get_safe(grid, y + vector_90[1] + vector_180[1], x + vector_90[0] + vector_180[0]):
                count += 1
    return count


def get_safe(grid, row, col):
    if row >= len(grid) or row < 0:
        return False
    if col >= len(grid[row]) or col < 0:
        return False
    return grid[row][col]

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)