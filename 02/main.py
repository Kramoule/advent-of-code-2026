import sys
from pathlib import Path

# Values are the distance traveled from red
WAYPOINTS = {
            "r": 6,
            "v": 5,
            "b": 4,
            "g": 3,
            "y": 2,
            "o": 1,
        }
def parse_data(data: str):
    file = Path(data)
    if not file.exists():
        print(f"Not a file. Parsing {data} as program...")
        return data

    return file.read_text()

def part1(program: str) -> int:

    length_pattern = len(WAYPOINTS)
    total_distance = 0

    curr_wp = WAYPOINTS["r"]

    for instr in program:
        next_wp = WAYPOINTS[instr]
        # This trick keeps me from testing the sign of distance
        distance = ((next_wp - curr_wp) + length_pattern) % length_pattern 
        # If the waypoints are the same color (distance above == 0), travel the total distance of a pattern
        total_distance += distance if distance else length_pattern
        # print(f"{next_wp}: {distance}, {total_distance = }")
        curr_wp = next_wp

    return total_distance

def part2(program: str) -> int:

    # We already ordered the WAYPOINTS dict by their descending distance from red (the starting point).

    # We recreate the program, repeating the colors by how many times they appear in the original input,
    # in the same order as the WAYPOINTS keys.
    new_program = "".join([color * program.count(color) for color in WAYPOINTS])

    # We execute the same algorithm as in part 1
    return part1(new_program)

def main(data: str):

    program = data.strip()

    print(f"Part 1: {part1(program)}")
    print(f"Part 2: {part2(program)}")

if __name__ == "__main__":
    data = parse_data(sys.argv[1])
    main(data)
