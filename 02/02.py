def solution(part1: bool, toy: bool = False) -> int:
    file = "toy" if toy else "input"
    with open(f'02/{file}.txt', 'r') as f:
        program = f.read().strip()

    waypoint_pattern = 'roygbv'

    positions = convert_program_to_positions(program, waypoint_pattern)
    position_count = len(waypoint_pattern)

    robot_pos = 0
    total_distance = 0
    if part1:
        for p in positions:
            total_distance += get_distance(robot_pos, p, position_count)
            robot_pos = p
    else:
        instruction_counts = build_instruction_count_map(positions)
        while instruction_counts:
            farthest_instruction = get_farthest_instruction(
                robot_pos,
                instruction_counts,
                position_count
            )
            total_distance += get_distance(robot_pos, farthest_instruction, position_count)
            robot_pos = farthest_instruction

    return total_distance

def convert_program_to_positions(program: str, pattern: str) -> list[int]:
    map = {c: i for (i, c) in enumerate(pattern)}
    return [map[c] for c in program]

def get_distance(robot_pos: int, new_pos: int, position_count: int) -> int:
    return (
        position_count
        if robot_pos == new_pos # must go to *next* one
        else (new_pos - robot_pos) % position_count
    )

def build_instruction_count_map(positions: list[int]) -> dict[int, int]:
    counts = {}
    for p in positions:
        counts[p] = counts.get(p, 0) + 1
    return counts

def get_farthest_instruction(
    pos: int,
    instruction_counts: dict[int, int],
    position_count: int
) -> int:
    for offset in range(0, -position_count, -1):
        desired_pos = (pos + offset) % position_count
        if instruction_counts.get(desired_pos):
            instruction_counts[desired_pos] -= 1
            if instruction_counts[desired_pos] == 0:
                del instruction_counts[desired_pos]
            return desired_pos
    raise RuntimeError("didn't find anything in instruction_count map?")


if __name__ == "__main__":
    print("part 1: ", solution(True))
    print("part 2: ", solution(False))