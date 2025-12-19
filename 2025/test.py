def normalize_position(pos):
    if pos < 0:
        pos += 100
        return pos
    elif pos >= 100:
        pos -= 100
        return pos
    else:
        return pos

position = 250
i = 0
while (position >= 100 or position < 0) :
    position = normalize_position(position)
    i += 1

print(f"Normalized position: {position}")
print(f"Number of times passed 0: {i}")