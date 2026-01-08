def normalize_position(pos):
    if pos < 0:
        pos += 100
        return pos
    elif pos >= 100:
        pos -= 100
        return pos
    else:
        return pos

def main():
    print("loading file input puzzle1-input.txt")
    i = 0
    position = 50
    with open("puzzle1-input.txt", "r") as file:
        lines = file.readlines()
        for line in lines:
            if (line[0] == "R"):
                position += int(line[1:])
                while (position >= 100 or position < 0) :
                    position = normalize_position(position)
                    if (position != 0):
                        i += 1
                if (position == 0):
                    i += 1

            else:
                position -= int(line[1:])
                while (position >= 100 or position < 0):
                    position = normalize_position(position)
                    if (position != 0):
                        i += 1
                if (position == 0):
                    i += 1
    print(f"The number of times we landed or passed position 0 is: {i}")

    
main()

