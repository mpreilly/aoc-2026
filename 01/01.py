
def solution(part1: bool, toy: bool = False) -> int:
    file = "toy" if toy else "input"
    with open(f"01/{file}.txt", "r") as file:
        ids = [int(l.strip()) for l in file.readlines()]

    counts = {}
    for id in ids:
        counts[id] = counts.get(id, 0) + 1

    sorted_by_count = sorted(
        counts.keys(),
        key=lambda k: counts[k],
        reverse=part1
    )

    result = (
        sorted_by_count[0]
        * sorted_by_count[1]
        * sorted_by_count[2]
    )

    return result


if __name__ == "__main__":
   print("part1: ", solution(part1=True))
   print("part2: ", solution(part1=False))