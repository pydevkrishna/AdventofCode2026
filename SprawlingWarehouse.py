#part 1
with open("SprawlingWarehouse.txt","r") as ifiles:
    ops=ifiles.read().splitlines()
val=2026

def operations(val,text):
    if "+" in text:
        val+=int(text[4])
    elif "-" in text:
        val=int(text[2])-val
    return val

for i in ops:
    text=i.split(" ")
    if ">" in text:
        if val>int(text[-1]):
            val=operations(val,text)
    elif "<" in text:
        if val<int(text[-1]):
            val=operations(val,text)
    else:
        val=operations(val,text)
print(val)

#part 2
def merge(ranges):
    ranges.sort()
    result=[]
    for lo,hi in ranges:
        if result and lo<=result[-1][1]+1:
            result[-1]=(result[-1][0],max(result[-1][1],hi))
        else:
            result.append((lo,hi))
    return result

def reverse(ranges,line):
    text=line.split()
    conditional="if" in text
    result=[]
    for lo,hi in ranges:
        if conditional:
            limit=int(text[-1])
            if text[-2]==">":
                a,b=lo,min(hi,limit)
            else:
                a,b=max(lo,limit),hi
            if a<=b:
                result.append((a,b))

        if text[3]=="+":
            a,b=lo-int(text[4]),hi-int(text[4])
        else:
            a,b=int(text[2])-hi,int(text[2])-lo
        if conditional:
            if text[-2]==">":
                a=max(a,limit+1)
            else:
                b=min(b,limit-1)
        if a<=b:
            result.append((a,b))
    return merge(result)

ranges=[(2026,2026)]
for line in reversed(ops):
    ranges=reverse(ranges,line)

count=sum(hi-lo+1 for lo,hi in ranges)
print(count)

