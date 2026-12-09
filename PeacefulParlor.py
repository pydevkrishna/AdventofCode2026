#part 1
with open("PeacefulParlor.txt","r",) as ifiles:
    grid=ifiles.read().splitlines()

costs={'|': 2,'-': 3,'F': 5,'7': 7,'L': 11,'J': 13}
dirs={'|': [(-1,0),(1,0)],'-': [(0,-1), (0,1)],'F': [(1,0),(0,1)],'7': [(1,0),(0,-1)],'L': [(-1,0),(0,1)],'J': [(-1,0),(0,-1)]}

def deduce(grid):
    R=len(grid)
    C=len(grid[0])
    grid=[list(row) for row in grid]
    changed=True
    while changed:
        changed=False
        for r in range(R):
            for c in range(C):
                if grid[r][c]!='.':
                    continue
                forced=[]
                possible=[]
                for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nr=r+dr
                    nc=c+dc
                    if 0<=nr<R and 0<=nc<C:
                        if grid[nr][nc] in dirs and (-dr,-dc) in dirs[grid[nr][nc]]:
                            forced.append((dr,dc))
                for ch in dirs:
                    ok=True
                    for dr,dc in forced:
                        if (dr,dc) not in dirs[ch]:
                            ok=False
                    if not ok:
                        continue
                    for dr,dc in dirs[ch]:
                        nr=r+dr
                        nc=c+dc
                        if not(0<=nr<R and 0<=nc<C):
                            ok=False
                        elif grid[nr][nc]=='#':
                            ok=False
                        elif grid[nr][nc]!='.' and (-dr,-dc) not in dirs[grid[nr][nc]]:
                            ok=False
                    if ok:
                        possible.append(ch)
                if len(possible)==1:
                    grid[r][c]=possible[0]
                    changed=True
    return grid

def printtime(grid):
    total=0
    for r in range(len(grid)):
        for c in range(len(grid[r])):
            if grid[r][c] in costs:
                total+=costs[grid[r][c]]*(1+r+1000*c)
    return total

print(printtime(deduce(grid)))

#part 2

moves=[(-1,0),(1,0),(0,-1),(0,1)]

def options(grid,r,c):
    forced=[]
    possible=[]
    for dr,dc in moves:
        nr=r+dr
        nc=c+dc
        if not(0<=nr<len(grid) and 0<=nc<len(grid[0])) or grid[nr][nc]=='#':
            continue
        if grid[nr][nc]=='.':
            possible.append((dr,dc))
        elif (-dr,-dc) in dirs[grid[nr][nc]]:
            forced.append((dr,dc))
            possible.append((dr,dc))
    return forced,possible

def closes(grid,r,c):
    for dr,dc in dirs[grid[r][c]]:
        nr=r+dr
        nc=c+dc
        prev=(r,c)
        seen={(r,c)}
        while 0<=nr<len(grid) and 0<=nc<len(grid[0]) and grid[nr][nc] in dirs:
            if (nr,nc)==(r,c):
                return True
            if (nr,nc) in seen:
                break
            seen.add((nr,nc))
            back=(prev[0]-nr,prev[1]-nc)
            if back not in dirs[grid[nr][nc]]:
                break
            nd=next(d for d in dirs[grid[nr][nc]] if d!=back)
            prev=(nr,nc)
            nr+=nd[0]
            nc+=nd[1]
    return False

def singleloop(grid):
    cells=[(r,c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c] in dirs]
    if any(ch=='.' for row in grid for ch in row):
        return False
    for r,c in cells:
        for dr,dc in dirs[grid[r][c]]:
            nr=r+dr
            nc=c+dc
            if not(0<=nr<len(grid) and 0<=nc<len(grid[0])) or (-dr,-dc) not in dirs.get(grid[nr][nc],[]):
                return False
    seen={cells[0]}
    stack=[cells[0]]
    while stack:
        r,c=stack.pop()
        for dr,dc in dirs[grid[r][c]]:
            pos=(r+dr,c+dc)
            if pos not in seen:
                seen.add(pos)
                stack.append(pos)
    return len(seen)==len(cells)

def repair(grid):
    grid=[list(row) for row in grid]
    while True:
        changed=False
        newcells=[]
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c]!='.':
                    continue
                forced,possible=options(grid,r,c)
                choices=[ch for ch in dirs if set(forced).issubset(dirs[ch]) and set(dirs[ch]).issubset(possible)]
                if not choices:
                    return None
                if len(choices)==1:
                    grid[r][c]=choices[0]
                    newcells.append((r,c))
                    changed=True
        dots=[(r,c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c]=='.']
        if dots and any(closes(grid,r,c) for r,c in newcells):
            return None
        if not changed:
            break
    if not dots:
        return grid if singleloop(grid) else None
    best=None
    for r,c in dots:
        forced,possible=options(grid,r,c)
        choices=[ch for ch in dirs if set(forced).issubset(dirs[ch]) and set(dirs[ch]).issubset(possible)]
        if not choices:
            return None
        if best is None or len(choices)<len(best[2]):
            best=(r,c,choices)
    r,c,choices=best
    for ch in choices:
        newgrid=[row[:] for row in grid]
        newgrid[r][c]=ch
        if not any('.' in row for row in newgrid) or not closes(newgrid,r,c):
            result=repair(newgrid)
            if result is not None:
                return result
    return None

fixed=repair(grid)
print(printtime(fixed))
