#part 1
with open("WordPass.txt","r",) as ifiles:
    words=ifiles.read().splitlines()
seeds="nvwdmbkh"
pstart=1240
plen=16
idx=0
gap=1
while len(seeds)<pstart+plen:
    seeds=seeds+seeds[idx:idx+gap:][::-1]
    idx+=1
    gap+=1
print(seeds[pstart-1:pstart+plen-1])

#part2
seeds="nvwdmbkh"
pstart=100000000000000+1240
plen=16
def blockend(gap):
    return len(seeds)+gap*(gap+1)//2
def charat(index):
    if index<len(seeds):
        return seeds[index]
    lo=1
    hi=1
    while blockend(hi)<=index:
        hi*=2
    while lo<hi:
        mid=(lo+hi)//2
        if blockend(mid)<=index:
            lo=mid+1
        else:
            hi=mid
    gap=lo
    prev=blockend(gap-1)
    pos=index-prev
    return charat(2*gap-2-pos)
print("".join(charat(index) for index in range(pstart-1,pstart-1+plen)))