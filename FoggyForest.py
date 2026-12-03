#part 1
with open("FoggyForest.txt","r",) as ifiles:
    grid=ifiles.read().splitlines()
n=len(grid)
m=len(grid[0])
count=0

for i in range(n):
    for j in range(m):
        if grid[i][j]!='#':
            continue

        for k in range(1,min(n-i,m-j)):
            if (grid[i][j+k]=='#' and grid[i+k][j]=='#' and grid[i+k][j+k]=='#'):
                count+=1
print(count)

#part 2
with open("FoggyForest.txt","r",) as ifiles:
    grid=ifiles.read().splitlines()
n=len(grid)
m=len(grid[0])
points=set()
for r in range(n):
    for c in range(m):
        if grid[r][c]=='#':
            points.add((r,c))
points=list(points)
count=0
for i in range(len(points)):
    for j in range(i+1,len(points)):
        r1,c1=points[i]
        r2,c2=points[j]
        dr=r2-r1
        dc=c2-c1
        sr=r1+r2
        sc=c1+c2
        # Other two corners
        if (sr-dc)%2!=0 or (sc+dr)%2!=0:
            continue
        b=((sr-dc)//2,(sc+dr)//2)
        d=((sr+dc)//2,(sc-dr)//2)
        if b in points and d in points:
            count += 1
print(count//2)
