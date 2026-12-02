#part 1
with open("FulminatingFarmland.txt","r",) as ifiles:
    s=ifiles.read()
check="roygbv"
ans=check.index(s[0]) if s[0]!="r" else 6
idx=ans
for i in range(1,len(s)):
    c1=check.index(s[i])
    c2=check.index(s[i-1])
    if c1>c2:
        ans+=c1-c2
    elif c1==c2:
        ans+=6
    else:
        ans+=(6-(c2-c1))
print(ans)

#part 2
from collections import Counter
with open("FulminatingFarmland.txt","r",) as ifiles:
    s=ifiles.read()
check="roygbv"
idx=0
dic=Counter(s)
ns="r"*dic["r"]+"v"*dic["v"]+"b"*dic["b"]+"g"*dic["g"]+"y"*dic["y"]+"o"*dic["o"]
ans=6
for i in range(1,len(ns)):
    c1=check.index(ns[i])
    c2=check.index(ns[i-1])
    if c1<c2:
        ans+=(6-c2+c1)
    elif c1==c2:
        ans+=6
    else:
        ans+=c1-c2
print(ans)
        