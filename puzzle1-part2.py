position = 50
i = 0

def calculate_hits(direction, position, steps):
    if direction == 'R':
        target = (100 - position) % 100
    else:
        target = position % 100
    
    if target == 0:
        count = steps // 100
    else:
        count = (steps - target) // 100 + 1 if target <= steps else 0
    return count

def calculate_position(direction, position, steps):
    hits = calculate_hits(direction, position, steps)
    global i
    i += hits
    if direction == 'L':
        new_pos = (position - steps) % 100
    else:
        new_pos = (position + steps) % 100
    return new_pos


if __name__ == '__main__':
    with open("puzzle1-input.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            print(f"Current position: {position}")
            position = calculate_position(line[0], position, int(line[1:]))

    print(f"The number of times we landed or passed position 0 is: {i}")