TREE = "#"

def solution(part1: bool, toy: bool = False) -> int:
    file = "toy" if toy else "input"
    with open(f'03/{file}.txt', 'r') as f:
        lines = f.readlines()
        map = [
            [c == TREE for c in l.strip()]
            for l in lines
        ]

    row_count = len(map)
    col_count = len(map[0])

    square_count = 0
    # need to check for top left corner of square, in all but last row/col
    for r, row in enumerate(map[:-1]):
        for c, pos in enumerate(row[:-1]):
            if not pos:
                continue
            if part1:
                # only need to look as far right as is possible to match down
                reach = min(row_count - r, col_count - c)
                for i in range(1, reach):
                    if map[r][c+i] and map[r+i][c] and map[r+i][c+i]:
                        square_count += 1
            else:
                square_count += find_roto_squares(r, c, map, row_count, col_count)
    return square_count

def find_roto_squares(
    start_r: int,
    start_c: int,
    map: list[list[bool]],
    row_count: int,
    col_count: int
) -> int:
    # find the second tree by looking right and possibly down.
    # then we know where the third and fourth trees would be.
    roto_square_count = 0
    # column bound: distance right to next tree == distance down to prev tree,
    #   so we can only go as far right as we have space down
    down_space_remaining = (row_count - 1) - start_r
    max_c = min(col_count - 1, start_c + down_space_remaining)
    for c in range(start_c + 1, max_c + 1):
        # row bound 1: distance down to next tree == distance left to prev tree.
        # row bound 2: if we've gone right x, then we're going to need
        #              to go an additional x DOWN from 2nd tree to 3rd tree.
        left_space_remaining = start_c
        right_distance = c - start_c
        max_r_by_down_space = (row_count - 1) - right_distance
        max_r = min(row_count - 1, start_r + left_space_remaining, max_r_by_down_space)
        for r in range(start_r, max_r + 1):
            if map[r][c]:
                # once you get the (right, down) distance to the second tree,
                # that'd be the same (down, left) distance going 2nd -> 3rd,
                # then the (left, up) distance to go 3rd -> 4th.
                down_distance = r - start_r
                third_tree_r = r + right_distance
                third_tree_c = c - down_distance
                fourth_tree_r = third_tree_r - down_distance
                fourth_tree_c = third_tree_c - right_distance
                if (
                    map[third_tree_r][third_tree_c] and map[fourth_tree_r][fourth_tree_c]
                ):
                    roto_square_count += 1

    return roto_square_count

if __name__ == "__main__":
    print("part 1: ", solution(True))
    print("part 2: ", solution(False))