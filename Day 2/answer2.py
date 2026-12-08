def main(file):
    pattern = "roygbv"
    ops = [c for c in file.readline().strip()]

    sort_order = "rvbgyo"
    ops = sorted(ops, key=lambda op: sort_order.index(op))

    pos = 0
    total_distance = 0
    for op in ops:
        signed_dist = pattern.index(op) - pos
        if signed_dist > 0:
            total_distance += signed_dist
        else:
            total_distance += len(pattern) + signed_dist
        pos = pattern.index(op)
    print(total_distance)


if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)