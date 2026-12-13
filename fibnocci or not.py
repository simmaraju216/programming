n=int(input())
a,b=0,1
p=0
while a<=n:
    if a==n:
        p+=1
    else:
        p=0
    c=a+b
    a=b
    b=c
if p==1:
    print('fibonacci')
else:
    print('not Fibonacci')

# r=4
# l=[]
# for i in range(r):
#     arr=list(map(int,input().split()))
#     l.append(arr)
# print(l)