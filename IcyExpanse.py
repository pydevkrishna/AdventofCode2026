import heapq
from collections import deque
from pathlib import Path
from bisect import bisect_left

#part 1
with open(Path(__file__).with_name("IcyExpanse.txt"),"r") as ifiles:
    mazes=ifiles.read().strip().split("\n\n")

mazes=[maze.splitlines() for maze in mazes]
maze1=mazes[0]
maze2=mazes[1]
maze3=mazes[2]
maze4=mazes[3]
maze5=mazes[4]

def minsteps(maze):
    rows=len(maze)
    cols=len(maze[0])
    cells=[(r,c) for r in range(rows) for c in range(cols) if maze[r][c]!='#']
    ids={pos:i for i,pos in enumerate(cells)}
    rats=[(r,c) for r,c in cells if maze[r][c]=='@']
    start=2*len(cells)
    end=start+1
    graph=[[] for i in range(end+1)]

    def addedge(a,b,cap,cost):
        graph[a].append([b,len(graph[b]),cap,cost])
        graph[b].append([a,len(graph[a])-1,0,-cost])

    for r,c in cells:
        i=ids[(r,c)]
        addedge(2*i,2*i+1,1,0)
        if maze[r][c]=='@':
            addedge(start,2*i,1,0)
        if maze[r][c]=='S':
            addedge(2*i+1,end,1,0)
        for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            pos=(r+dr,c+dc)
            if pos in ids:
                addedge(2*i+1,2*ids[pos],1,1)

    flow=0
    total=0
    ans=[0]*len(graph)
    while flow<len(rats):
        dist=[float('inf')]*len(graph)
        prev=[None]*len(graph)
        dist[start]=0
        todo=[(0,start)]
        while todo:
            d,node=heapq.heappop(todo)
            if d!=dist[node]:
                continue
            for i,edge in enumerate(graph[node]):
                nxt,rev,cap,cost=edge
                newdist=d+cost+ans[node]-ans[nxt]
                if cap and newdist<dist[nxt]:
                    dist[nxt]=newdist
                    prev[nxt]=(node,i)
                    heapq.heappush(todo,(newdist,nxt))
        for i in range(len(graph)):
            if dist[i]<float('inf'):
                ans[i]+=dist[i]
        node=end
        while node!=start:
            before,i=prev[node]
            edge=graph[before][i]
            total+=edge[3]
            edge[2]-=1
            graph[node][edge[1]][2]+=1
            node=before
        flow+=1
    return total
res=1
for i,maze in enumerate(mazes):
    res*=minsteps(maze)
print(res)

#part 2
def mininstructions(maze):
    rows=len(maze)
    cols=len(maze[0])
    cells={r*cols+c for r in range(rows) for c in range(cols) if maze[r][c]!='#'}
    rats=tuple(sorted(r*cols+c for r in range(rows) for c in range(cols) if maze[r][c]=='@'))
    shelters=sorted(r*cols+c for r in range(rows) for c in range(cols) if maze[r][c]=='S')
    moves=[(-1,0),(1,0),(0,-1),(0,1)]
    nexts=[]
    for dr,dc in moves:
        nxt=[0]*(rows*cols)
        for p in range(rows*cols):
            r=p//cols
            c=p%cols
            nr=r+dr
            nc=c+dc
            if p in cells and 0<=nr<rows and 0<=nc<cols and nr*cols+nc in cells:
                nxt[p]=nr*cols+nc
            else:
                nxt[p]=p
        nexts.append(nxt)

    distances=[]
    for shelter in shelters:
        dist={shelter:0}
        todo=deque([shelter])
        while todo:
            p=todo.popleft()
            r=p//cols
            c=p%cols
            for dr,dc in moves:
                nr=r+dr
                nc=c+dc
                q=nr*cols+nc
                if 0<=nr<rows and 0<=nc<cols and q in cells and q not in dist:
                    dist[q]=dist[p]+1
                    todo.append(q)
        distances.append(dist)
    levels=sorted({d for dist in distances for d in dist.values()})

    bits=(rows*cols).bit_length()
    mask=(1<<bits)-1

    def encode(pos):
        return sum(p<<(i*bits) for i,p in enumerate(sorted(pos)))

    def canmatch(pos,limit):
        matched=[-1]*len(shelters)
        def place(i,used):
            for j in range(len(shelters)):
                if j not in used and distances[j].get(pos[i],float('inf'))<=limit:
                    used.add(j)
                    if matched[j]<0 or place(matched[j],used):
                        matched[j]=i
                        return True
            return False
        for i in range(len(pos)):
            if not place(i,set()):
                return False
        return True

    def heuristic(pos):
        low=max(min(dist.get(p,float('inf')) for dist in distances) for p in pos)
        if low==float('inf'):
            return low
        lo=bisect_left(levels,low)
        hi=len(levels)-1
        while lo<hi:
            mid=(lo+hi)//2
            if canmatch(pos,levels[mid]):
                hi=mid
            else:
                lo=mid+1
        return levels[lo]

    start=encode(rats)
    queue=[(heuristic(rats),0,start)]
    best={start:0}
    while queue:
        estimate,steps,state=heapq.heappop(queue)
        if steps!=best[state]:
            continue
        pos=[(state>>(i*bits))&mask for i in range(len(rats))]
        if all(p in shelters for p in pos):
            return steps
        occupied=set(pos)
        for d in range(4):
            if d==0:
                order=pos
            elif d==1:
                order=sorted(pos,key=lambda p:(-(p//cols),p%cols))
            elif d==2:
                order=pos
            else:
                order=sorted(pos,key=lambda p:(p//cols,-(p%cols)))
            dest={}
            for p in order:
                q=nexts[d][p]
                if q!=p and q in occupied and dest[q]==q:
                    q=p
                dest[p]=q
            if all(dest[p]==p for p in pos):
                continue
            nxt=encode(dest.values())
            newsteps=steps+1
            if newsteps<best.get(nxt,float('inf')):
                best[nxt]=newsteps
                newpos=sorted(dest.values())
                estimate=newsteps+heuristic(newpos)
                heapq.heappush(queue,(estimate,newsteps,nxt))

res=1
for i,maze in enumerate(mazes):
    steps=mininstructions(maze)
    res*=steps
print(res)