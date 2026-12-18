n=int(input())
array=list(map(int,input().split()))
t=int(input())
c=0
for i in range(n):
    for j in range(i+2,n):
        if array[i]+array[j]==t:
            c+=1
print(c)


