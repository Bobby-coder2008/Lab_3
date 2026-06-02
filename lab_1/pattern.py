BLACK = '\u001b[40m'
WHITE = '\u001b[47m'
END = '\u001b[0m'
line = ' '*2

circles = [(0, 20, 40), (80, 20, 40)]

for y in range(80):
    for x in range(80):
        pixel = WHITE
        for cx, cy, r in circles:
            distance = ((x - cx)**2 + (y - cy)**2)**0.5
            if abs(distance - r) <= 4 and y >= cy:
                pixel = BLACK
                break
        print(f'{pixel}{line}{END}', end='')
    print()