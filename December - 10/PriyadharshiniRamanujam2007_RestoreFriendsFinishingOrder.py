n,m=map(int,input().split())
p=list(map(int,input().split()))
f=list(map(int,input().split()))
for i in range(n):
    for j in range(m):
        if p[i] == f[j]:
            print(p[i], end=" ")
            break