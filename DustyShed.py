#part 1
from collections import Counter
with open("DustyShed.txt","r",) as ifiles:
    arr=ifiles.read().splitlines()
dic=Counter(arr)
ans=dic.most_common(3)
res=1
for i,j in ans:
    res*=int(i)
print(res)

#part 2
from collections import Counter
with open("DustyShed.txt","r",) as ifiles:
    arr=ifiles.read().splitlines()
dic=Counter(arr)
ans=dic.most_common()[:-3-1:-1]
res=1
for i,j in ans:
    res*=int(i)
print(res)