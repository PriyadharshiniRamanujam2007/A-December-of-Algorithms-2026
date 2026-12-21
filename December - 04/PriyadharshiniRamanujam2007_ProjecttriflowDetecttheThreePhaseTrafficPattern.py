n=int(input())
arr=list(map(int,input().split())) 
i=0
while i<n-1 and arr[i]<arr[i+1]:
    i+=1
p=i
while i<n-1 and arr[i]>arr[i+1]:
    i+=1
q=i

while i<n-1 and arr[i]<arr[i+1]:
    i+=1
if p>0 and q>p and q!=n-1 and i==n-1:
    print('true')
else:
    print('false')