n, m, k = map(int, input().split())
a = list(map(int, input().split()))
b = list(map(int, input().split()))
i = 0
j = 0
count = 0
while i < n and j < m:
    if a[i] <= b[j]:
        element = a[i]
        i += 1
    else:
        element = b[j]
        j += 1

    count += 1
    if count == k:
        print(element)
        break

if count < k:
    if i < n:
        print(a[i + (k - count) - 1])
    else:
        print(b[j + (k - count) - 1])