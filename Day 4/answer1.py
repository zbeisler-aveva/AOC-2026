def main(file):
    colors = ["r", "o", "y", "g", "b", "v"]
    barcodes = [line.strip() for line in file.readlines()]
    barcode_sum = 0
    for barcode in barcodes:
        done = False
        patterns = [""]
        for idx, c in enumerate(barcode):
            if c == "?":
                patterns = [pattern + color for color in colors for pattern in patterns]
            else:
                patterns = [pattern + c for pattern in patterns]
            for pattern in patterns:
                if is_match(pattern, barcode):
                    barcode_sum += idx + 1
                    done = True
                    break
            if done:
                break
    print(barcode_sum)


def is_match(pattern, barcode):
    pattern_position = 0
    for c in barcode:
        if c != "?" and c != pattern[pattern_position]:
            return False
        pattern_position += 1
        pattern_position %= len(pattern)
    return True



if __name__ == "__main__":
    print(is_match("r", "???????"))
    with open("input.txt", "r") as file:
        main(file)