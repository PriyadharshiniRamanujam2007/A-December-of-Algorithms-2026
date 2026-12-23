n,x=map(int,input().split())
arr=list(map(int,input().split()))
l=0
c=0
min_len=n+1
for r in range(n):
    c+=arr[r]
    while c>x:
        min_len=min(min_len,r-l+1)
        c-=arr[l]
        l+=1
if min_len==n+1:
    print(0)
else:
    print(min_len)
