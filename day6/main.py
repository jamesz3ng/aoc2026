from collections import defaultdict, deque
from functools import cache

def parse_input(line):
    separator_pos = line.index('-')
    u = int(line[:separator_pos])
    connections = line[separator_pos + 1:].split(',')
    connections = [int(line) for line in connections]
    return u, connections

def main():
    adj = defaultdict(list)

    def dfs(node, cur_traversal, traversals_required, visited):
        if cur_traversal >= traversals_required:
            return [node]
        res = []
        visited.add(node)
        for nei in adj[node]:
            if len(adj[nei]) != 4 and cur_traversal != 0 or nei in visited:
                continue
            res.extend(dfs(nei, cur_traversal + 1, traversals_required, visited))
        return res

    with open('input.txt', 'r') as file:
        input = file.read().splitlines()
        for line in input:
            u, connections = parse_input(line)
            adj[u].extend(connections)
            for con in connections:
                adj[con].append(u)
        starting_nodes = [node for node, connections in adj.items() if len(connections) == 2]
        num_grids = (len(adj) - 1) // 4
        traversals_required = num_grids // 4
        ans = {node for node in dfs(starting_nodes[0], 0, traversals_required, set())}
        for i in range(1, len(starting_nodes)):
            node = starting_nodes[i]
            cur_nodes = {node for node in dfs(node, 0, traversals_required, set())}
            ans = ans.intersection(cur_nodes)
        print(ans)
    print(0)


if __name__ == "__main__":
    main()
