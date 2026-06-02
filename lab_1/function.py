BLACK = '\u001b[40m'
WHITE = '\u001b[47m'
END = '\u001b[0m'



rx=list(set(round(i*0.01,3) for i in range(1, 11)))
ry=list(set(round(1/i,3) for i in rx))
res = []
for i in range(len(ry)):
    res.append([rx[i],ry[i]])
print(res)

for y in range(10):
    for x in range(10):
        print(f'{res[y][0]}{WHITE * (x-1)}{BLACK}{WHITE * (10 - (x))}')
print(f' 0  {' '.join(map(str, (i[1] for i in res)))}')




