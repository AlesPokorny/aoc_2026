from collections import defaultdict

from utils import load_input

DAY = 6


class Node:
    def __init__(self, x: str):
        self.id = int(x)

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return other and self.id == other.id

    def __repr__(self):
        return str(self.id)


class Graph:
    def __init__(self, data: list[str]):
        self.graph = defaultdict(set)

        for line in data:
            node_a, rest = line.split("-")

            for node_b in rest.split(","):
                self.add_edge(Node(node_a), Node(node_b))

    def add_edge(self, a: Node, b: str):
        self.graph[a].add(b)
        self.graph[b].add(a)

    def get_neighbors(self, node: Node) -> set[Node]:
        return self.graph[node]

    def __len__(self):
        return len(self.graph)

    def to_grid(self) -> list[list[Node]]:
        corner_node = min(self.graph, key=lambda node: len(self.graph[node]))

        corner_neighbors = self.get_neighbors(corner_node)

        if len(corner_neighbors) != 2:
            raise ValueError(f"Weird 2d corner with {len(corner_neighbors)} neighbors, ey?")

        grid = [[corner_node], []]
        right_node = corner_neighbors.pop()
        bottom_node = corner_neighbors.pop()
        grid[0].append(right_node)
        grid[1].append(bottom_node)
        placed_nodes = {corner_node, right_node, bottom_node}

        while True:
            right_node_neighbors = {node for node in self.get_neighbors(right_node) if node != grid[0][-2]}
            bottom_node = next(node for node in right_node_neighbors & self.get_neighbors(bottom_node))

            grid[1].append(bottom_node)
            placed_nodes.add(bottom_node)
            next_node = right_node_neighbors - {bottom_node}

            if len(next_node) == 0:
                break

            right_node = next_node.pop()
            grid[0].append(right_node)
            placed_nodes.add(right_node)

        while True:
            new_row = []

            for top_node in grid[-1]:
                not_placed_nodes = self.get_neighbors(top_node) - placed_nodes

                if len(not_placed_nodes) == 0:
                    break

                next_node = not_placed_nodes.pop()

                new_row.append(next_node)
                placed_nodes.add(next_node)

            if len(new_row) == 0:
                break

            grid.append(new_row)

        return grid


def part_1(is_test: bool) -> int:
    data = load_input(DAY, is_test)

    graph = Graph(data)
    grid = graph.to_grid()

    middle_node = grid[len(grid) // 2][len(grid[0]) // 2]
    return middle_node.id


def transform_target_node(current, desired, target):
    ox, oy = current[0]
    pts = [(x - ox, y - oy) for x, y in current[1:]] + [(target[0] - ox, target[1] - oy)]
    dx, dy = desired[0]
    goal = [(x - dx, y - dy) for x, y in desired[1:]]

    for mirrored in (False, True):
        if mirrored:
            pts = [(-x, y) for x, y in pts]
        for _ in range(4):
            if pts[:2] == goal:
                tx, ty = pts[2]
                return tx + dx, ty + dy
            pts = [(-y, x) for x, y in pts]


def part_2(is_test: bool) -> tuple[int, int]:
    data = load_input(DAY, is_test)
    graph = Graph(data)

    grid = graph.to_grid()

    target_node = Node(7) if is_test else Node(2026)
    other_nodes = [Node(1), Node(2), Node(3)]
    desired_coords = [(11, 20), (10, 22), (12, 20)] if is_test else [(47, 30), (29, 59), (56, 35)]

    node_coords = {}

    for y, row in enumerate(grid):
        for node in other_nodes + [target_node]:
            try:
                x = row.index(node)
                node_coords[node] = (x, y)
            except ValueError:
                continue

    return transform_target_node([node_coords[node] for node in other_nodes], desired_coords, node_coords[target_node])
