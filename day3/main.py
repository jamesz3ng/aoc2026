from itertools import combinations



def part1(input):
    m, n = len(input), len(input[0])
    tree_positions = set()
    squares = 0
    for r in range(m):
        for c in range(n):
            if input[r][c] == "#":
                tree_positions.add((r, c))
    tree_positions_list = sorted(list(tree_positions))
    print(input)
    print(tree_positions)
    for i in range(len(tree_positions_list)):
        for j in range(i + 1, len(tree_positions_list)):
            r1, c1 = tree_positions_list[i]
            r2, c2 = tree_positions_list[j]
            # if r2 > r1 and c2 > c1:
            y_diff = r2 - r1
            x_diff = c2 - c1
            if x_diff != y_diff:
                continue
            print((r1, c1), (r2, c2))
            if (r1, c2) in tree_positions and (r2, c1) in tree_positions:
                squares += 1
    return squares

def part2(input):
    m, n = len(input), len(input[0])
    tree_positions = set()
    squares = 0
    for r in range(m):
        for c in range(n):
            if input[r][c] == "#":
                tree_positions.add((r, c))
    tree_positions_list = sorted(list(tree_positions))
    seen = set()
    for i in range(len(tree_positions_list)):
        for j in range(i + 1, len(tree_positions_list)):
            r1, c1 = tree_positions_list[i]
            # assume that j is a point that is adjacent to the i point
            r2, c2 = tree_positions_list[j]
            diff = c2 - c1
            y_offset = r2 - r1
            br = (r2 + diff, c2 - y_offset)
            bl = (r1 + diff, c1 - y_offset)
            # print((r1, c1), (r2, c2), br, bl, "pos")
            if tuple(sorted([(r1, c1), (r2, c2), br, bl])) not in seen:
                if br in tree_positions and bl in tree_positions:
                    seen.add(tuple(sorted([(r1, c1), (r2,c2), br, bl])))
                    squares += 1
    # print(seen)
    return squares

def main():
    with open('input.txt', 'r') as file:
        input = file.read().strip().split()
        print(input[-1][-1])
        print(len(input[0]))
        print(input)
    # input = '''
    # #######
    # #######
    # #######
    # #######
    # #######
    # #######
    # #######
    # '''.split()
    # for r in range(len(input)):
    #     for c in range(len(input)):
    #         input[r][c] = input_st
    print(part2(input))


if __name__ == "__main__":
    main()
