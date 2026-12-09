def main(file):
    barcodes = [line.strip() for line in file.readlines()]
    barcode = "".join(barcodes)
    for pattern_length in range(1, len(barcode)):
        failed = False
        pattern = barcode[:pattern_length]
        for offset, c in enumerate(pattern):
            bound_char = c
            for idx in range(offset, len(barcode), len(pattern)):
                if barcode[idx] == "?":
                    pass
                elif bound_char == "?":
                    bound_char = barcode[idx]
                elif barcode[idx] == bound_char:
                    pass
                else:
                    failed = True
                    break
            if failed:
                break
        if not failed:
            print(pattern_length)
            return

if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)