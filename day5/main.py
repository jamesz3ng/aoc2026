import math
from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Append:
    a: int  # [A]


@dataclass(frozen=True)
class Mul:
    a: int  # [*A]


@dataclass(frozen=True)
class Div:
    a: int  # [/A]


@dataclass(frozen=True)
class Transform:
    a: int
    b: int


@dataclass(frozen=True)
class Oct:
    pass


@dataclass(frozen=True)
class Bksp:
    pass


def calculate_value(buttons, cur_value=0):
    for item in buttons:
        match item:
            case Append(a):
                cur_value = cur_value * 10 + a
            case Mul(a):
                cur_value *= a
            case Div(a):
                cur_value = math.floor(cur_value / a)
            case Transform(a, b):
                new_value = ""
                for v in str(cur_value):
                    if int(v) == a:
                        new_value += f"{b}"
                    else:
                        new_value += v
                cur_value = int(new_value)
            case Oct():
                octal = oct(cur_value)
                cur_value = int(octal[2:])
            case Bksp():
                cur_value //= 10
    return cur_value


def parse_button(s):
    s = s.strip().removeprefix("[").removesuffix("]")
    if s == "oct":
        return Oct()
    elif s == "bksp":
        return Bksp()
    elif s.startswith("*"):
        return Mul(int(s[1:]))
    elif s.startswith("/"):
        return Div(int(s[1:]))
    elif len(s) == 4:
        return Transform(int(s[0]), int(s[-1]))
    else:
        return Append(int(s[0]))


def part1(input):
    ans_input_set = set()
    for i in range(len(input)):
        ans_input_set.add(tuple([input[i]]))
        for j in range(len(input)):
            ans_input_set.add(tuple([input[i], input[j]]))
            for k in range(len(input)):
                ans_input_set.add(tuple([input[i], input[j], input[k]]))
    # print(list(ans_input_set))
    ans_set = set()
    for tup in list(ans_input_set):
        cur_buttons = []
        for button in tup:
            cur_buttons.append(parse_button(button))
        ans_set.add(calculate_value(cur_buttons))
    print(sum(list(ans_set)))


def part2(input):
    ans_set = set()
    buttons = [parse_button(button) for button in input]
    queue = deque([0])

    while queue:
        cur_value = queue.popleft()
        for button in buttons:
            new_value = calculate_value([button], cur_value)
            if new_value not in ans_set and new_value < 10000:
                ans_set.add(new_value)
                queue.append(new_value)
    return sum(list(ans_set))


def main():
    with open("input.txt", "r") as file:
        input = file.read().split()
        print(part2(input))


if __name__ == "__main__":
    main()
