import heapq
from collections import deque

with open("UnfathomableWorkshop.txt","r") as ifiles:
    lines=ifiles.read().splitlines()

rooms={}
i=0
while i<len(lines):
    if lines[i].startswith("Room "):
        name=lines[i].split('"')[1]
        i+=1
        while i<len(lines) and not lines[i].strip():
            i+=1
        rec=[]
        while i<len(lines) and lines[i].strip().isalnum():
            rec.append(lines[i].strip())
            i+=1
        while i<len(lines) and not lines[i].strip():
            i+=1
        maze=[]
        while i<len(lines) and lines[i].strip() and set(lines[i].strip())<=set("#."):
            maze.append(lines[i].strip())
            i+=1
        rooms[name]=(rec,maze)
    else:
        i+=1

dirs=[(-1,0),(0,1),(1,0),(0,-1)]

def base(maze):
    n=len(maze)
    ports=[(0,n//2),(n//2,n-1),(n-1,n//2),(n//2,0)]
    result=[]
    for sr,sc in ports:
        dist={(sr,sc):0}
        todo=deque([(sr,sc)])
        while todo:
            r,c=todo.popleft()
            for dr,dc in dirs:
                nr=r+dr
                nc=c+dc
                if 0<=nr<n and 0<=nc<n and maze[nr][nc]=="." and (nr,nc) not in dist:
                    dist[(nr,nc)]=dist[(r,c)]+1
                    todo.append((nr,nc))
        result.append([dist.get(p,float("inf")) for p in ports])
    return result

def expand(name,dist):
    grid=rooms[name][0]
    n=len(grid)
    graph=[[] for _ in range(n*n*4)]

    def node(r,c,d):
        return (r*n+c)*4+d

    for r in range(n):
        for c in range(n):
            mat=dist[grid[r][c]]
            for a in range(4):
                for b in range(4):
                    if a!=b and mat[a][b]<float("inf"):
                        graph[node(r,c,a)].append((node(r,c,b),mat[a][b]))
            if c+1<n:
                a=node(r,c,1)
                b=node(r,c+1,3)
                graph[a].append((b,1))
                graph[b].append((a,1))
            if r+1<n:
                a=node(r,c,2)
                b=node(r+1,c,0)
                graph[a].append((b,1))
                graph[b].append((a,1))

    result=[]
    for a in range(4):
        best=[float("inf")]*len(graph)
        todo=[]
        for r in range(n):
            for c in range(n):
                if (a==0 and r==0) or (a==1 and c==n-1) or (a==2 and r==n-1) or (a==3 and c==0):
                    p=node(r,c,a)
                    best[p]=0
                    heapq.heappush(todo,(0,p))
        while todo:
            cost,p=heapq.heappop(todo)
            if cost!=best[p]:
                continue
            for q,step in graph[p]:
                newcost=cost+step
                if newcost<best[q]:
                    best[q]=newcost
                    heapq.heappush(todo,(newcost,q))
        result.append([min(best[node(r,c,b)] for r in range(n) for c in range(n) if (b==0 and r==0) or (b==1 and c==n-1) or (b==2 and r==n-1) or (b==3 and c==0)) for b in range(4)])
    return result

def solve(rooms,levels):
    dist={name:base(maze) for name,(rec,maze) in rooms.items()}
    for i in range(levels):
        dist={name:expand(name,dist) for name in rooms}
    return dist["T"][3][1]
print(solve(rooms,9))