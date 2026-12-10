def parse_op(op):
    if op == "bksp":
        return lambda x: x // 10
    elif op == "oct":
        return lambda x: int(f"{x:o}")
    elif len(op) == 4:
        return lambda x: int(str(x).replace(op[0], op[3]))
    elif op[0] == "*":
        return lambda x: x * int(op[1])
    elif op[0] == "/":
        return lambda x: x // int(op[1])
    else:
        return lambda x: 10 * x + int(op[0])


def main(file):
    ops = [parse_op(op[1:-1]) for op in file.readline().strip().split(" ")]
    values = { 0 }
    for _ in range(3):
        new_values = set()
        for value in values:
            for op in ops:
                new_values.add(op(value))
        values = values.union(new_values)
    print(sum(values))




if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)