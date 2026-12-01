import math
from collections import Counter


def bottom_k_most_frequent_elements(array, k):
    n = len(array)
    freq = [[] for _ in range(n + 1)]
    id_freq = Counter(array)
    for id, f in id_freq.items():
        freq[f].append(id)

    ans = []
    idx = 0
    while len(ans) != k:
        if freq[idx]:
            for id in freq[idx]:
                if len(ans) < k:
                    ans.append(id)
        idx += 1
    return ans


def top_k_most_frequent_elements(array, k):
    n = len(array)
    freq = [[] for _ in range(n + 1)]
    id_freq = Counter(array)
    for id, f in id_freq.items():
        freq[f].append(id)

    ans = []
    idx = n
    while len(ans) != k:
        if freq[idx]:
            for id in freq[idx]:
                if len(ans) < k:
                    ans.append(id)
        idx -= 1
    return ans


def main():
    with open("input.txt", "r") as file:
        input = list(map(int, file.read().split()))
        common_ids = bottom_k_most_frequent_elements(input, 3)
        ans = math.prod(common_ids)
        print(ans)


if __name__ == "__main__":
    main()
