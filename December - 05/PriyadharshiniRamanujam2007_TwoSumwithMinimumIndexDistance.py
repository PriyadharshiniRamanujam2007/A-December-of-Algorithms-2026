N,T,D=map(int,input().split())
A=list(map(int,input().split()))
for j in range(N):
    found=0
    for i in range(j):
        if j-i>=D and A[i]+A[j]==T:
            print(i,j)
            found=1
            break
    if found==1:
        break

if found==0:
    print(-1,-1)