import math
import sys
from collections import defaultdict, deque
from functools import cache

sys.setrecursionlimit(10000)


def parse_input(line):
    separator_pos = line.index("-")
    u = int(line[:separator_pos])
    connections = line[separator_pos + 1 :].split(",")
    connections = [int(line) for line in connections]
    return u, connections


def main():
    adj = defaultdict(list)

    def reachable_nodes(starting_node, steps):
        seen = set()
        end_nodes = set()

        def dfs(node, step):
            if step == steps:
                end_nodes.add(node)
                return
            state = (node, step)
            if state in seen:
                return
            seen.add(state)

            for nei in adj[node]:
                if len(adj[nei]) != 4 and step != 0:
                    continue
                dfs(nei, step + 1)

        dfs(starting_node, 0)
        return end_nodes

    with open("input.txt", "r") as file:
        input = file.read().splitlines()
        for line in input:
            u, connections = parse_input(line)
            adj[u].extend(connections)
            for con in connections:
                adj[con].append(u)
        starting_nodes = [
            node for node, connections in adj.items() if len(connections) == 2
        ]
        traversals_required = math.sqrt(len(adj)) - 1
        ans = {node for node in reachable_nodes(starting_nodes[0], traversals_required)}
        for i in range(1, len(starting_nodes)):
            node = starting_nodes[i]
            cur_nodes = {node for node in reachable_nodes(node, traversals_required)}
            ans = ans.intersection(cur_nodes)
        print(len(ans))
        print(ans)
    print(0)


if __name__ == "__main__":
    main()
