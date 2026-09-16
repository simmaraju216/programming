#123->312->231
def circle(n):
    dc=len(str(n))
    p=10**(dc-1)
    c=0
    while c<dc:
        print(n)
        r=n%10
        n=r*p+(n//10)
        c+=1
n=int(input())
circle(n)
