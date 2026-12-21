s = input()
R = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
c = 0
if 1 <= len(s) <= 15 and all(i in R for i in s):
    for i in range(len(s)):
        if i < len(s)-1 and R[s[i]] < R[s[i+1]]:      
            c -= R[s[i]]
        else:
            c += R[s[i]]
d_sum=0
d=c
for i in range(len(str(d))):
    d_sum+=d%10
    d//=10

print(c,d_sum)
