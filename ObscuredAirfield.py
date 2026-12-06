#part 1
from collections import defaultdict, deque
def build():
    graph=defaultdict(set)
    with open("ObscuredAirfield.txt","r") as ifiles:
        data=ifiles.read()
    for line in data.strip().splitlines():
        node,neighbors=line.strip().split("-")
        for nei in neighbors.split(","):
            graph[node].add(nei)
            graph[nei].add(node)
    return graph

def bfs(graph, start):
    dist={start:0}
    q=deque([start])
    while q:
        node=q.popleft()
        for nei in graph[node]:
            if nei not in dist:
                dist[nei]=dist[node]+1
                q.append(nei)
    return dist

def solve(graph):
    corners=[node for node in graph if len(graph[node])==2]

    distances=[]
    for corner in corners:
        distances.append(bfs(graph,corner))

    best=float('inf')
    center=None

    for node in graph:
        curr=max(d[node] for d in distances)
        if curr<best:
            best=curr
            center=node
    return center
graph=build()
print(solve(graph))

#part 2

from collections import defaultdict, deque

def build():
    graph=defaultdict(set)
    with open("ObscuredAirfield.txt","r") as ifiles:
        data=ifiles.read()
    for line in data.strip().splitlines():
        node,neighbors=line.strip().split("-")
        for nei in neighbors.split(","):
            graph[node].add(nei)
            graph[nei].add(node)
    return graph

def bfs(graph, start):
    dist={start:0}
    q=deque([start])
    while q:
        node=q.popleft()
        for nei in graph[node]:
            if nei not in dist:
                dist[nei]=dist[node]+1
                q.append(nei)
    return dist

def solve(graph):
    corners=[node for node in graph if len(graph[node])==2]

    corner=corners[0]
    d1=bfs(graph,corner)
    opp=max(d1,key=d1.get)

    other=next(n for n in corners if n!=corner and n!=opp)
    d2=bfs(graph,other)

    n=d1[opp]//2+1

    pos={}
    for node in graph:
        r=(d1[node]+d2[node]-(n-1))//2
        c=(d1[node]-d2[node]+(n-1))//2
        pos[node]=(r,c)

    # Known coordinates
    targets={
        "1":(47,30),
        "2":(29,59),
        "3":(56,35)
    }

    # Try all rotations and reflections
    directions=[(1,0),(-1,0),(0,1),(0,-1)]

    r1,c1=pos["1"]
    x1,y1=targets["1"]

    for rx,ry in directions:
        for cx,cy in directions:
            if rx*cx+ry*cy!=0:
                continue

            valid=True

            for node in ["2","3"]:
                r,c=pos[node]
                x=x1+(r-r1)*rx+(c-c1)*cx
                y=y1+(r-r1)*ry+(c-c1)*cy

                if (x,y)!=targets[node]:
                    valid=False
                    break

            if valid:
                r,c=pos["2026"]
                x=x1+(r-r1)*rx+(c-c1)*cx
                y=y1+(r-r1)*ry+(c-c1)*cy
                return x,y

    return None

graph=build()
print(solve(graph))
