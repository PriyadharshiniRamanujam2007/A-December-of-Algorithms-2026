num=int(input())
def add(n):
    s = 0
    while n>0:
        s += n % 10
        n //= 10
    if s >= 10:
        return add(s)
    else:
        return s
print(add(num))