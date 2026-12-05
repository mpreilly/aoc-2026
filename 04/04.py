def solution(part1: bool, toy: bool = False):
    file = "toy" if toy else "input"
    part = "" if not toy else ("_part1" if part1 else "_part2")
    with open(f'04/{file}{part}.txt', 'r') as f:
        input = f.read().strip()

    if part1:
        barcodes = input.splitlines()
    else:
        barcodes = [input.replace("\n", "")]

    return sum(min_instructions(b) for b in barcodes)

def min_instructions(barcode: str) -> int:
    unique_chars = len({c for c in barcode if c != "?"})
    if unique_chars == 0:
        return 1
    max_len = len(barcode)
    for pattern_len in range(unique_chars, max_len):
        if check_pattern(barcode, pattern_len):
            return pattern_len
    return max_len

def check_pattern(barcode: str, pattern_len):
    pattern = [c for c in barcode[:pattern_len]]
    for pattern_start in range(pattern_len, len(barcode), pattern_len):
        max_pattern_index = min(len(barcode) - pattern_start, pattern_len)
        for pattern_index in range(max_pattern_index):
            barcode_char = barcode[pattern_start+pattern_index]
            if barcode_char == "?" or pattern[pattern_index] == barcode_char:
                # we're good here, move on with the check.
                pass
            elif pattern[pattern_index] == "?":
                # pattern now needs to have this char here to work.
                pattern[pattern_index] = barcode_char
            else:
                return False
    return True

if __name__ == "__main__":
    print("part 1: ", solution(part1=True, toy=False))
    print("part 2: ", solution(part1=False, toy=False))