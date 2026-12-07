from fractions import Fraction as F
#both part 1 and part 2
with open("LavaFlows.txt","r",) as ifiles:
    lines=[i.replace(","," ").split() for i in ifiles]

names={line[0] for line in lines}
for line in lines:
    if line[2]=="between":
        names.update((line[3],line[5]))
    elif line[2]!="at":
        names.add(line[5])
columns={name:index for index,name in enumerate(sorted(names))}
equations=[]

for line in lines:
    row={columns[line[0]]:F(1)}
    if line[2]=="at":
        value=(F(int(line[3])),F(int(line[4])))
    elif line[4]=="from":
        row[columns[line[5]]]=row.get(columns[line[5]],F(0))-1
        value=(F(int(line[2])),F(int(line[3])))
    else:
        row[columns[line[0]]]=F(2)
        row[columns[line[3]]]=row.get(columns[line[3]],F(0))-1
        row[columns[line[5]]]=row.get(columns[line[5]],F(0))-1
        value=(F(0),F(0))
    equations.append(({i:v for i,v in row.items() if v},value))

basis={}
for source,value in equations:
    row=source.copy()
    value=list(value)
    while row:
        pivot=min(row)
        if pivot not in basis:
            factor=row[pivot]
            basis[pivot]=({i:v/factor for i,v in row.items()},[v/factor for v in value])
            break
        factor=row[pivot]
        old,oldvalue=basis[pivot]
        for i,v in old.items():
            row[i]=row.get(i,F(0))-factor*v
            if not row[i]:
                del row[i]
        value=[v-factor*w for v,w in zip(value,oldvalue)]

for pivot in sorted(basis,reverse=True):
    old,oldvalue=basis[pivot]
    for other in basis:
        row,value=basis[other]
        if other<pivot and pivot in row:
            factor=row[pivot]
            for i,v in old.items():
                row[i]=row.get(i,F(0))-factor*v
                if not row[i]:
                    del row[i]
            basis[other]=(row,[v-factor*w for v,w in zip(value,oldvalue)])

for name in ("SHOVEL","X"):
    column=columns[name]
    row,value=basis.get(column,({},None))
    result=tuple(i.numerator if i.denominator==1 else i for i in value)
    print(name,result)