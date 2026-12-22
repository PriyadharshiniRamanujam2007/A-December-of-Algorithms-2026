n,m=map(int,input().split())
a=list(map(int,input().split())) if n>0 else []
b=list(map(int,input().split())) if m>0 else []

c=[]
i=j=0

while i<n and j<m:
    if a[i]<b[j]:
        if a[i]>=0:
            c.append(a[i])
        i+=1
    else:
        if b[j]>=0:
            c.append(b[j])
        j+=1

while i<n:
    if a[i]>=0:
        c.append(a[i])
    i+=1

while j<m:
    if b[j]>=0:
        c.append(b[j])
    j+=1

if len(c)==0:
    print("[]")
else:
    print(*c)