file = open('lab_works/lab_4/loot.txt')
table = [i.split('\t') for i in file]
def coolnes(item):
    return int(item[2])/int(item[1])

items =[[i[0],int(i[1]),int(i[2]),coolnes(i)] for i in table]
for i in range(len(items)):
    if items[i][0]=='d':
        items.pop(i)
        break

items.sort(key=lambda x: x[3], reverse = True)
survival_points = 15
backpack = [[],[],[]]
cells=8


for item in items:
    if cells-item[1]>=0:
        if item[1]==1:
            backpack[0].append(item)
            cells-=item[1]
        if item[1]==2:
            backpack[1].append(item)
            cells-=item[1]
        if item[3]==1:
            backpack[2].append(item)
            cells-=item[1]
            
def done_backpack_f(backpack):
    done_backpack = []
    for chapter in backpack:
        for item in chapter:
            counter = item[1]
            while counter>0:
                done_backpack.append([item[0]])
                counter-=1
    done_backpack.append(['d'])        
    return done_backpack

print('идеальный набор:')
print(done_backpack_f(backpack))
print('другие наборы:')