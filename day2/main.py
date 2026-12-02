from collections import Counter

COLOUR_DISTANCE_TO_RED = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
_COLOURS = ["r", "o", "y", "g", "b", "v"]


def part1(input):
    prev_colour = "r"
    ans = 0
    for colour in input:
        if prev_colour == colour:
            ans += 6
        else:
            ans += (
                COLOUR_DISTANCE_TO_RED[colour] - COLOUR_DISTANCE_TO_RED[prev_colour]
            ) % 6

        prev_colour = colour
    return ans


def part2(colours):
    colour_freq = Counter(colours)
    new_colours = []
    prev_colour = "r"

    while len(new_colours) < len(colours):
        start = _COLOURS.index(prev_colour)
        for offset in range(len(_COLOURS)):
            c = _COLOURS[(start - offset) % len(_COLOURS)]
            if colour_freq[c] > 0:
                new_colours.append(c)
                colour_freq[c] -= 1
                prev_colour = c
                break
    ans = "".join(new_colours)
    return part1(ans)


def main():
    with open("input.txt", "r") as file:
        input = file.read().strip()
        # input = "rybryb"
        print(part1(input))
        print(part2(input))


if __name__ == "__main__":
    main()
