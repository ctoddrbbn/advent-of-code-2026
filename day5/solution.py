import re
from functools import cache

buttons = []
numbers = set()
with open("input.txt") as f:
    buttons = f.read().split(" ")

def operation(op: str, num: int) -> int:
    if re.search(r'\[\d\]', op):
        num = num * 10 + int(op[1])
    elif re.search(r'\[\*\d\]', op):
        num = num * int(op[2])
    elif re.search(r'\[/\d\]', op):
        num = num // int(op[2])
    elif re.search(r'\[\d->\d\]', op):
        num = list(str(num))
        for i, n in enumerate(num):
            if n == op[1]:
                num[i] = op[4]
        num = int(''.join(num))
    elif op == '[oct]':
        num = int(f"{num:o}")
    elif op == '[bksp]':
        num = num // 10

    return num

stack = [0]
while stack:
    num = stack.pop()
    if num in numbers or len(str(num)) > 4:
        continue

    numbers.add(num)

    for button in buttons:
        number = operation(button, num)
        if number not in numbers:
            stack.append(number)

print(sum(numbers))
