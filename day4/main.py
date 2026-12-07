from itertools import batched

def part1(input):
    total = 0
    for line in input:
        unique_chars = {char for char in line if char != '?'}
        if len(unique_chars) <= 1:
            total += 1
            continue
        instructions = len(unique_chars)
        while True:
            idx_char = {}
            original_instruction_num = instructions
            for cur_section in batched(line, instructions):
                # print(cur_section, instructions)
                for i, c in enumerate(cur_section):
                    if c != '?':
                        if i in idx_char and idx_char[i] != c:
                            instructions += 1
                            break
                        idx_char[i] = c
                if original_instruction_num != instructions:
                    break
            # print(line, instructions)
            if original_instruction_num == instructions:
                break
        total += instructions
    return total

def main():
    with open('input.txt', 'r') as file:
        input = file.read().splitlines()
        input = ["".join(input)]
        print(part1(input))


if __name__ == '__main__':
    main()
