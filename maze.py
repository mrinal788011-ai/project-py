"""Find a shortest route through a tile map."""
import argparse
from collections import deque
from pathlib import Path

DEMO = "S..#.\n##.#.\n.....\n.###.\n...#G"


def solve(rows):
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("Use a nonempty rectangular grid.")
    cells = {(r, c): tile for r, row in enumerate(rows) for c, tile in enumerate(row)}
    if set(cells.values()) - set("#.SG"):
        raise ValueError("Use only # . S G tiles.")
    if any(list(cells.values()).count(tile) != 1 for tile in "SG"):
        raise ValueError("Include exactly one S and one G.")
    start = next(pos for pos, tile in cells.items() if tile == "S")
    queue = deque([start])
    parent = {start: None}
    while queue:
        pos = queue.popleft()
        if cells[pos] == "G":
            steps = 0
            while parent[pos] is not None:
                pos = parent[pos]
                steps += 1
                if pos != start:
                    cells[pos] = "*"
            print("\n".join("".join(cells[r, c] for c in range(len(row))) for r, row in enumerate(rows)))
            return f"Shortest route: {steps} steps"
        r, c = pos
        for neighbor in ((r-1, c), (r+1, c), (r, c-1), (r, c+1)):
            if neighbor not in parent and cells.get(neighbor, "#") != "#":
                parent[neighbor] = pos
                queue.append(neighbor)
    return "No route found."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", nargs="?", type=Path)
    args = parser.parse_args()
    try:
        grid = args.map.read_text(encoding="utf-8") if args.map else DEMO
        print(solve(grid.splitlines()))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
