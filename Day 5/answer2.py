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
    ops = {op: parse_op(op[1:-1]) for op in file.readline().strip().split(" ")}
    values = { 0 }
    while True:
        prev_len = len(values)
        print(prev_len)
        for value in values.copy():
            for op in ops.values():
                values.add(apply(value, op))
        if len(values) == prev_len:
            break
    print(sum(values))

def apply(num, op):
    new_num = op(num)
    if new_num >= 10_000:
        return num
    return new_num

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)