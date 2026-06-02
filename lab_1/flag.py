RED = '\u001b[41m'
BLUE = '\u001b[44m'
WHITE = '\u001b[47m'
END = '\u001b[0m'
line = ' '*2

colors = [RED, WHITE, BLUE]
for i in range(2):
    for j in range(3):
        if (i==0):
            print (f'{colors[j]}{line}{END}')
        else:
            print (f'{colors[2-j]}{line}{END}')
