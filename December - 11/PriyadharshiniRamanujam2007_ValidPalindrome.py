s=str(input())
s=s.lower()
p=0
q=len(s)-1
while p<q:
    if not  s[p].isalnum():
        p+=1
    elif not s[q].isalnum():
        q-=1
    elif s[p] != s[q]:
        print('False')
        break
    else:
        p+=1
        q-=1
else:
    print('True')