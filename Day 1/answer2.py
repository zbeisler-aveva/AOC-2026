from collections import defaultdict

def main(file):
    counts = defaultdict(int)
    for line in file.readlines():
        idx = int(line.strip())
        counts[idx] += 1
    bottom_three = sorted(counts.items(), reverse=False, key=lambda tup: tup[1])[:3]
    print(bottom_three[0][0] * bottom_three[1][0] * bottom_three[2][0])


if __name__ == "__main__":
    with open("input.txt", "r") as file:
        main(file)