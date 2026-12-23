n=int(input())
registrations=list(map(int,input().split()))
c=0
for i in range(n):
    c+=registrations[i]
    print(c,end=' ')