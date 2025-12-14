from day1_input import test, my_input


def extract_input(input_str: str) -> tuple[int, list[int]]:
    instructions = []
    zeros = 0
    for inst in input_str.splitlines():
        num = int(inst[1:])
        if num > 100:
            zeros += num // 100
        num %= 100
        instructions.append(-num if inst[0] == "L" else num)
    return zeros, instructions


def get_password(input_str: str) -> int:
    zeros, instructions = extract_input(input_str)
    start, previous = 50, 50
    for inst in instructions:
        start += inst
        if start == 0:
            zeros += 1
        if start not in range(100):
            start %= 100
            if previous != 0:
                zeros += 1
        previous = start
    return zeros

if __name__ == "__main__":
    print(f"The second test-password to open the door is: {get_password(test)}")
    print(f"The second password to open the door is: {get_password(my_input)}")