n=int(input())
s=list(input().split())
s.sort(key=len)
print(*s)