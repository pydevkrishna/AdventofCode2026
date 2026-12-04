#part 1 
with open("PerilousPier.txt","r") as ifiles:
    arr=ifiles.read().splitlines()
ans=0
for barcode in arr:
    n=len(barcode)
    for i in range(1,n+1):
        flag=True
        for check in range(i):
            colors={barcode[j] for j in range(check,n,i) if barcode[j]!="?"}
            if len(colors)>1:
                flag=False
                break
        if flag:
            ans+=i
            break
print(ans)


#part 2
barcode=""
with open("PerilousPier.txt","r") as ifiles:
    n=ifiles.readlines()
    for line in n:
        barcode+=line.strip()
ans=0
n=len(barcode)
for i in range(1,n+1):
    flag=True
    for check in range(i):
        colors={barcode[j] for j in range(check,n,i) if barcode[j]!="?"}
        if len(colors)>1:
            flag=False
            break
    if flag:
        ans+=i
        break
print(ans)
