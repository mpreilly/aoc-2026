from abc import ABC, abstractmethod
from collections import deque
from dataclasses import dataclass

class Button(ABC):
    def __init__(self, s: str):
        # really just for debugging
        self.s = s

    @abstractmethod
    def apply(self, cur: str) -> str:
        pass

    def apply_capped(self, cur: str) -> str:
        new_val = self.apply(cur)
        return new_val if len(new_val) <= 4 else cur

    def __str__(self) -> str:
        return "[" + self.s + "]"

class Appender(Button):
    def __init__(self, value: str):
        super().__init__(value)
        self.value = value

    def apply(self, cur: str) -> str:
        if cur == "0":
            return self.value
        return cur + self.value

class Multiplier(Button):
    def __init__(self, s: str):
        super().__init__(s)
        # remove *
        self.value = int(s[1:])

    def apply(self, cur: str) -> str:
        return str(int(cur) * self.value)

class Divider(Button):
    def __init__(self, s: str):
        super().__init__(s)
        # remove /
        self.value = int(s[1:])

    def apply(self, cur: str) -> str:
        return str(int(cur) // self.value)

class Replacer(Button):
    def __init__(self, s: str):
        super().__init__(s)
        self.a, self.b = s.split("->")

    def apply(self, cur: str) -> str:
        return cur.replace(self.a, self.b)

class Octer(Button):
    def __init__(self):
        super().__init__("oct")

    def apply(self, cur: str) -> str:
        return oct(int(cur))[2:]

class Backspace(Button):
    def __init__(self):
        super().__init__("bksp")

    def apply(self, cur: str) -> str:
        if len(cur) == 1:
            return "0"
        return cur[:-1]

def build_button(s: str) -> Button:
    # remove [ ]
    s = s[1:-1]
    if s == "bksp":
        return Backspace()
    if s == "oct":
        return Octer()
    if "->" in s:
        return Replacer(s)
    if "/" in s:
        return Divider(s)
    if "*" in s:
        return Multiplier(s)
    return Appender(s)

@dataclass
class FrontierItem:
    val: str
    presses: list[str]

MAX_BUTTON_PRESSES = 3

def solution(part2: bool = False, toy: bool = False, debug: bool = False) -> int:
    file = "toy" if toy else "input"
    with open(f'05/{file}.txt', 'r') as f:
        input = f.read().strip()
    buttons = [build_button(s) for s in input.split(" ")]
    reached = set()
    frontier = deque([FrontierItem("0", [])])
    while frontier:
        cur_item = frontier.pop()
        if cur_item.val not in reached:
            if debug:
                print(f"{cur_item.val}: {" ".join(cur_item.presses)}")
            reached.add(cur_item.val)
            if len(cur_item.presses) < MAX_BUTTON_PRESSES or part2:
                for b in buttons:
                    presses_copy = cur_item.presses.copy()
                    presses_copy.append(str(b))
                    new_val = b.apply_capped(cur_item.val)
                    frontier.appendleft(FrontierItem(new_val, presses_copy))
    return sum(int(n) for n in reached)

if __name__ == "__main__":
    print("part 1: ", solution(toy=False, debug=False))
    print("part 2: ", solution(part2=True, toy=False, debug=False))
