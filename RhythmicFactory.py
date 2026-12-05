#part 1
with open("RhythmicFactory.txt","r",) as ifiles:
    ops=ifiles.read().split(" ")
    
def change(hehe,op):
    return hehe+op[1:-1]
def mul(hehe,op):
    return str(int(hehe)*int(op[op.index("*")+1:-1]))
def div(hehe,op):
    return str(int(hehe)//int(op[op.index("/")+1:-1]))
def change2(hehe,op):
    n1=op[1:op.index("-")]
    n2=op[op.index(">")+1:-1]
    return hehe.replace(n1,n2)
def octal(hehe):
    return oct(int(hehe))[2:]
def bksp(hehe):
    return str(hehe)[:-1] if len(str(hehe))>1 else "0"

def apply(hehe,op):
    if "*" in op:
        hehe=mul(hehe,op)
    elif "/" in op:
        hehe=div(hehe,op)
    elif ">" in op:
        hehe=change2(hehe,op)
    elif "o" in op:
        hehe=octal(hehe)
    elif "b" in op:
        hehe=bksp(hehe)
    else:
        hehe=change("" if hehe=="0" else hehe,op)
    return str(int(hehe)) if hehe else "0"

def solve(ops):
    current={"0"}
    reached={"0"}
    for i in range(3):
        nxt=set()
        for hehe in current:
            for op in ops:
                nxt.add(apply(hehe,op))
        reached|=nxt
        current=nxt
    return sum([int(x) for x in reached])

print(solve(ops))

#part 2
with open("RhythmicFactory.txt","r",) as ifiles:
    ops=ifiles.read().split(" ")
    
def change(hehe,op):
    return hehe+op[1:-1]
def mul(hehe,op):
    return str(int(hehe)*int(op[op.index("*")+1:-1]))
def div(hehe,op):
    return str(int(hehe)//int(op[op.index("/")+1:-1]))
def change2(hehe,op):
    n1=op[1:op.index("-")]
    n2=op[op.index(">")+1:-1]
    return hehe.replace(n1,n2)
def octal(hehe):
    return oct(int(hehe))[2:]
def bksp(hehe):
    return str(hehe)[:-1] if len(str(hehe))>1 else "0"

def apply(hehe,op):
    prev=hehe
    if "*" in op:
        hehe=mul(hehe,op)
    elif "/" in op:
        hehe=div(hehe,op)
    elif ">" in op:
        hehe=change2(hehe,op)
    elif "o" in op:
        hehe=octal(hehe)
    elif "b" in op:
        hehe=bksp(hehe)
    else:
        hehe=change("" if hehe=="0" else hehe,op)
    hehe=str(int(hehe)) if hehe else "0"
    if len(hehe)>4:
        return prev
    return hehe

def solve(ops):
    reached={"0"}
    current={"0"}
    while current:
        nxt=set()
        for hehe in current:
            for op in ops:
                value=apply(hehe,op)
                if value not in reached:
                    nxt.add(value)
        reached|=nxt
        current=nxt
    return sum([int(x) for x in reached])

print(solve(ops))